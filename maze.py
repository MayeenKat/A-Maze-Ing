from random import Random

N,E,S,W = 1,2,4,8

class Cell:
    def __init__(self):
        self.walls = 15
        self.visited = False

class MazeGenerator:
    def __init__(self, width:int, height:int, seed:int|None=None):
        self.width=width
        self.height=height
        self.rand=Random(seed)
        self.grid=[[Cell() for _ in range(width)] for _ in range(height)]

    def generate(self):
        stack=[(0,0)]
        self.grid[0][0].visited=True
        dirs=[(0,-1,N,S),(1,0,E,W),(0,1,S,N),(-1,0,W,E)]
        while stack:
            x,y=stack[-1]
            neigh=[]
            for dx,dy,w,ow in dirs:
                nx,ny=x+dx,y+dy
                if 0<=nx<self.width and 0<=ny<self.height and not self.grid[ny][nx].visited:
                    neigh.append((nx,ny,w,ow))
            if neigh:
                nx,ny,w,ow=self.rand.choice(neigh)
                self.grid[y][x].walls &= ~w
                self.grid[ny][nx].walls &= ~ow
                self.grid[ny][nx].visited=True
                stack.append((nx,ny))
            else:
                stack.pop()

    def save(self, filename, entry, exit_):
        with open(filename,"w",encoding="utf-8") as f:
            for row in self.grid:
                f.write("".join(format(c.walls,"X") for c in row)+"\n")
            f.write("\n")
            f.write(f"{entry}\n{exit_}\n")
            f.write("PATH_PLACEHOLDER\n")
