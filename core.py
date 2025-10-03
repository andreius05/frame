import socket
import sys
import json

DEBUG = 1



def parse_header_to_dict(header:str):
    result = {} # Here is dict of headers
    i = 0
    for line in header.split("\n"):
        i+=1
        if i ==1:
            continue
        j = 0
        buffer = ""
        for char in line:
            if char == ":":
                value = line[j+1:-1]
                result[buffer] = value.strip()
                break
            buffer+=char
            j+=1
    return result




class MCwrapper:
    def __init__(self):
        self.routes = {} # Something like this {(path,method):func to do}

    def route(self,path,method="GET"):
        def deco(func):
            self.routes[(path,method)] = func
            return func
        return deco


    def get(self,path):
        return self.route(path)


    def post(self,path):
        return self.route(path,method="POST")


    def put(self,path):
        pass


    def delete(self,path):
        pass


    def patch(self,path):
        pass

    def run(self,ip="127.0.0.1",port = 7777):
        with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as sock:
            sock.bind((ip,port))
            sock.listen()

            print(f"Server running on ip:{ip} and on port:{port}")
            print(f"You can check server by enter this ip address  {ip}:{port}")


            while True:
                conn,addrs = sock.accept()

                request = conn.recv(1024).decode()

                if not request:
                    conn.close()
                    continue
                requestt = request
                request = request.split(" ")
                method = request[0]
                path = request[1]

                if method == "GET":
                    response = self.routes.get((path,method),lambda:"404 not found")()                      
                    conn.sendall(f"HTTP/1.1 200 OK\n\n{response}".encode())
                    conn.close()

                elif method == "POST":
                    headers,body = requestt.split("\r\n\r\n",1)
                    handle = self.routes.get((path,method),lambda:"404 not found loser")
                    
                    if DEBUG:
                        print(parse_header_to_dict(headers))
                        print(f"Headers:{headers}")
                        print(f"Body:{body}")

                        print(f"Method:{method}")
                        print(f"Path:{path}")
                    
                    headers_dict = parse_header_to_dict(headers)

                    print(headers_dict)
                    
                    if headers_dict["Content-Type"] == "application/json" and body:
                        print("JSON body")
                        print("STILL WORKING ON IT")
                        
                        # Here i wanna some check like if type(body) == dict:
                            #pass

                        data = json.loads(body)
                        if handle(data)!="404 not found loser":
                            response = handle(data)
                            conn.sendall(f"HTTP/1.1 200 OK\n\n{response}".encode())
                            conn.close()
                        else:
                            print("OOPS")
                            response = "404 not found"
                            conn.sendall(f"HTTP/1.1 404 Not Found\n\n{response}".encode())
                            conn.close()

                    else:
                        response = "Sorry but now only can work with json body info"
                        conn.sendall(f"HTTP/1.1 501 Not Implemented\n\n{response}".encode())
                        conn.close()

                else:
                    print("WOW")
                    conn.close()

if __name__ == '__main__':
    app = MCwrapper()
    
    @app.get("/")
    def home():
        return "SOSI HUI EBLAN"

    @app.post("/create_user")
    def create_user(data):
        return {"msg":f"Created user: {data['username']}"}

    app.run()                
