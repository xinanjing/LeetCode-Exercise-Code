class Solution:  
    def findFarmland(self, land):
        m = len (land)
        n =  len (land[0])
        res = []
        for i in range (m):
            for j in range (n):
                if land[i][j] == 1:
                    r1 , c1 = i,j
                    r2 , c2 = i,j
                    while r2 + 1 < m and land[r2 +1][j] ==1 :
                        r2 += 1
                    while c2 +1 < n and land[i][c2 +1] ==1:
                        c2 += 1
                    res.append ([r1 ,c1 , r2 , c2])

                    for  x in range(r1 , r2+1):
                        for y in range (c1 , c2+1):
                            land[x][y] = 0
        return res 


'''
class Solution: // 类  Solution
def findFarmland(self, land):  // 函数入口，`land` 就是传入的二进制矩阵

m = len (land)  // m：矩阵一共有多少行
n =  len (land[0])  // n:矩阵一共有多少列
在 Python 里, 二维列表（题目叫二维数组）本质是：列表里面的每一个元素，又是一个列表
比如：land = [[1,0,0],[0,1,1],[0,1,1]]
land本身是外层大列表，里面放了 3 个小列表：[1,0,0]、[0,1,1]、[0,1,1]
len(land)统计外层列表有多少个元素 → 就是行数m = 3
land[0]取第 0 行，也就是第一个小列表 [1,0,0]：len(land[0])得到这个一行有几个元素 → 列数n= 3
land[i]：第i行
land[i][j]：第 `i` 行、第 `j` 列的元素
外层列表长度 = 行数；任意一行内部列表长度 = 列数，这就是 Python 表示矩阵的常规方式

`res = []`:用来保存答案，每一项是[r1, c1, r2, c2]。

两层 `for` 循环：
for i in range(m):   //遍历每一行
    for j in range(n):

`if land[i][j] == 1`:找到一块农场的起点。

`r1, c1 = i, j`
`r1,c1`：这块矩形农场的左上角坐标。
`r2, c2 = i, j`：先暂时把右下角也设成这个点，后面再往外扩。

第一个 while：向下找底边：
while r2 + 1 < m and land[r2 +1][j] ==1 :
    r2 += 1
在当前这一列，只要下一行还没出边界、并且值是 1，就往下走，更新 `r2`，最后 `r2` 就是矩形最下面一行。

第二个 while：向右找右边：
while c2 +1 < n and land[i][c2 +1] ==1:
    c2 += 1
在当前这一行，只要右边一列没出边界、并且值是 1，就往右走，更新 `c2`，最后 `c2` 就是矩形最右列。

res.append([r1 ,c1 , r2 , c2])：把这块农场的左上、右下坐标存进结果列表。
res是提前建好的空列表，用来收集所有农场组的答案。`append(...)`：列表自带方法，往`res`的末尾追加一个新元素
`[r1, c1, r2, c2]`：是一个小数组，按题目要求的格式：
`r1, c1`：左上角坐标
`r2, c2`：右下角坐标

双重 for 循环清零：
for x in range(r1 , r2+1):
    for y in range (c1 , c2+1):
        land[x][y] = 0
把这块矩形里面所有的 `1`全部改成 `0`。
作用：下次外层循环扫到这里的时候，不会再次当成新农场重复统计。

`return res`
全部扫描完成，返回所有农场组信息。


'''