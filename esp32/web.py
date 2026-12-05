import asyncio
import json
import config

class Web:
    def __init__(self, app):
        self.app = app
        self.clients = 0

    async def reply(self, writer, code, value):
        body = json.dumps(value).encode()
        writer.write(('HTTP/1.1 %s\r\nContent-Type: application/json; charset=utf-8\r\nContent-Length: %d\r\nCache-Control: no-store\r\nConnection: close\r\n\r\n' % (code,len(body))).encode())
        writer.write(body)
        await writer.drain()

    async def handle(self, reader, writer):
        self.clients += 1
        try:
            if self.clients>3:
                await self.reply(writer,'503 Busy',{'error':'Proovi uuesti.'})
                return
            line = await asyncio.wait_for(reader.readline(),3)
            if len(line)>256:
                raise ValueError('Liiga pikk päring.')
            method,path,_ = line.decode().strip().split(' ')
            headers = {}
            size = len(line)
            for _ in range(30):
                line = await asyncio.wait_for(reader.readline(),3)
                size += len(line)
                if size>4096:
                    raise ValueError('Päised liiga pikad.')
                if line in (b'\r\n',b'\n'):
                    break
                if not line:
                    return
                k,v = line.decode().split(':',1)
                headers[k.lower()] = v.strip()
            else:
                raise ValueError('Liiga palju päiseid.')
            if method=='GET' and path=='/':
                import os
                length = os.stat('www/index.html')[6]
                writer.write(('HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\nContent-Length: %d\r\nConnection: close\r\n\r\n' % length).encode())
                with open('www/index.html','rb') as f:
                    while True:
                        chunk = f.read(1024)
                        if not chunk:
                            break
                        writer.write(chunk)
                        await writer.drain()
            elif method=='GET' and path=='/api/state':
                await self.reply(writer,'200 OK',self.app.state())
            elif method=='POST' and path in ('/api/settings','/api/simulation','/api/start','/api/stop'):
                if headers.get('x-smoker')!='1' or not headers.get('content-type','').startswith('application/json'):
                    await self.reply(writer,'403 Forbidden',{'error':'Kasuta kontrolleri veebilehte.'})
                    return
                n = int(headers.get('content-length','0'))
                if not 0<n<=2048:
                    raise ValueError('Vigane päringu suurus.')
                body = await asyncio.wait_for(reader.readexactly(n),3)
                data = json.loads(body)
                self.app.action(path,data)
                await self.reply(writer,'200 OK',{'ok':True})
            else:
                await self.reply(writer,'404 Not Found',{'error':'Lehte ei ole.'})
        except ValueError as e:
            try:
                await self.reply(writer,'400 Bad Request',{'error':str(e)})
            except Exception:
                pass
        except Exception as e:
            print('HTTP:',str(e))
        finally:
            self.clients -= 1
            try:
                writer.close()
                await writer.wait_closed()
            except Exception:
                pass

async def serve(app,port=80):
    web = Web(app)
    server = await asyncio.start_server(web.handle,'0.0.0.0',port)
    try:
        while True:
            await asyncio.sleep(3600)
    finally:
        server.close()
        await server.wait_closed()
