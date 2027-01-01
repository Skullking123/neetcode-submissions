class Solution:
    def rotateTheBox(self, boxGrid: List[List[str]]) -> List[List[str]]:
        
        m = len(boxGrid) # num of rows
        n = len(boxGrid[0]) # num of cols

        res = [["."] * m for _ in range(n)]
        


        # col # -> queue of objs
        # max num of objs is n
        obst = {}

        for row in range(m):
            place = n - 1
            print(f"begining: {place}") # 
            # go through the rows backwards
            # range(n)
            for col in range(n - 1, -1, -1):
                if boxGrid[row][col] == ".":
                    continue
                elif boxGrid[row][col] == "*":
                    # copy this * into the right place in res
                    res[col][-row + m - 1] = "*"
                    place = col - 1
                else: # boxGrid[row][col] == "#"
                    # copy this stone into place
                    print(col, place)
                    res[place][-row + m - 1] = "#"
                    place = place - 1
                print(place)
        
        # -x + len(m)
        # -x + 1
        # col 0 -> col 1
        # col 1 -> 0

        # -x + len(m)
        # -x + 2
        # col 0 -> col 2
        # col 1 -> col 1
        # col 2 -> col 0

        # for row in res:
        #     print(row)

        return res
