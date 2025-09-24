import socket

class MCwrapper:
    def __init__(self):
        self.routes = {}
    
    def get(self,path):
        def decorator(func):
            self.routes[(path,"GET")] = func
            return func
        return decorator

            
    def post(self,path):
        def deco(func,params):
            self.routes[(path,"POST")] = (func,params)
            return func
        return deco


    def put(self,path):
        def deco(func,params):
            self.routes[(path,"PUT")] = (func,params)
            return func
        return deco


    def delete(self,path):
        def deco(func,params):
            self.routes[(path,"DELETE")] = (func,params)
            return func
        return deco

    
    def path(self,path):
        pass


    def route(self,path,method = "GET"):
        def decorator(func):
            self.routes[path] = func
            return func
        return decorator


    def run(self,host = "127.0.0.1",port = 7777):
        with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
            s.bind((host,port))
            s.listen()

            print(f"Server running on {host} and port:{port}")

            while True:
                conn,addrs = s.accept()
                request = conn.recv(1024).decode()

                if not request:
                    conn.close()
                    continue
                requestt = request
                request = request.split(" ")
                print(len(request))
                print(request)

                method = request[0]
                path = request[1]
                if method == "GET":
                    response = self.routes.get(path,lambda:"404 Not found route")
                elif method == "POST":
                    headers, body = requestt.split("\r\n\r\n", 1)
                    print(type(headers))
                    headers = headers.split("\n")
                    print(f"HEADERS:{headers}")
                    print(f"body:{body}")
                elif method == "UPDATE":
                    pass
                elif method == "DELETE":
                    pass

                response = self.routes.get(path,lambda:"404 Not Found route")()
                
                conn.sendall(f"HTTP/1.1 200 OK\n\n{response}".encode())
                conn.close()



app = MCwrapper()

@app.route("/")
def home():
    return "SOSI HUI"



if __name__ == '__main__':
    app.run()

