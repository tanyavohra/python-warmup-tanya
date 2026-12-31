class Router:
    def __init__(self,name,ip,status):
        self.name=name
        self.ip=ip
        self.status=status

    def connect(self):
        if self.status=="Connected":
            print("Already connected!")
        else:
            self.status="Connected"
            print(f"Connecting...." )
            print(self.status)
            print()

    def disconnect(self):
        if self.status=="Disconnected":
            print("Already disconnected!")
        else:
            self.status="Disconnected"
            print("Disconnecting...")
            print(self.status)
            print()

home_router= Router("Home","192.168.1.3","Connected")
home_router.connect()
home_router.disconnect()
home_router.disconnect()
home_router.connect()