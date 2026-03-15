class Node:
    def __init__(self, name, node_type="dir", size=0):
        self.name = name
        self.type = node_type
        self.size = size
        self.children = {}
        self.permissions = "rwx"


class FileSystem:
    def __init__(self, quota=50):
        self.root = Node("/")
        self.current = self.root
        self.path = []
        self.quota = quota
        self.used_space = 0

    
    def mkdir(self, name):
        if name in self.current.children:
            print("Directory already exists")
        else:
            self.current.children[name] = Node(name, "dir")
            print("Directory created")

    def touch(self, name, size=1):
        if self.used_space + size > self.quota:
            print("Disk quota exceeded")
            return

        if name in self.current.children:
            print("File already exists")
        else:
            self.current.children[name] = Node(name, "file", size)
            self.used_space += size
            print("File created")

    def ls(self):
        if not self.current.children:
            print("Empty directory")
        else:
            for item in self.current.children.values():
                print(f"{item.name} ({item.type}) [{item.permissions}]")

    def cd(self, name):
        if name == "..":
            if self.path:
                self.current = self.root
                self.path.pop()

                temp = self.root
                for p in self.path:
                    temp = temp.children[p]

                self.current = temp
        elif name in self.current.children and self.current.children[name].type == "dir":
            self.current = self.current.children[name]
            self.path.append(name)
        else:
            print("Directory not found")

    def rm(self, name):
        if name not in self.current.children:
            print("File or Directory not found")
            return

        node = self.current.children[name]

        if node.type == "file":
            self.used_space -= node.size

        del self.current.children[name]
        print("Removed successfully")

    def pwd(self):
        print("/" + "/".join(self.path))

    def chmod(self, name, perm):
        if name in self.current.children:
            self.current.children[name].permissions = perm
            print("Permissions updated")
        else:
            print("File/Directory not found")

fs = FileSystem()

print("Virtual File System Simulator")
print("Commands: mkdir, touch, ls, cd, rm, pwd, chmod, exit")

while True:

    command = input(">> ").split()

    if len(command) == 0:
        continue

    cmd = command[0]

    if cmd == "mkdir":
        if len(command) < 2:
            print("Usage: mkdir <foldername>")
        else:
            fs.mkdir(command[1])

    elif cmd == "touch":
        if len(command) < 2:
            print("Usage: touch <filename> [size]")
        else:
            size = int(command[2]) if len(command) > 2 else 1
            fs.touch(command[1], size)

    elif cmd == "ls":
        fs.ls()

    elif cmd == "cd":
        if len(command) < 2:
            print("Usage: cd <foldername>")
        else:
            fs.cd(command[1])

    elif cmd == "rm":
        if len(command) < 2:
            print("Usage: rm <name>")
        else:
            fs.rm(command[1])

    elif cmd == "pwd":
        fs.pwd()

    elif cmd == "chmod":
        if len(command) < 3:
            print("Usage: chmod <name> <permissions>")
        else:
            fs.chmod(command[1], command[2])

    elif cmd == "exit":
        print("Exiting File System Simulator")
        break

    else:
        print("Invalid command")