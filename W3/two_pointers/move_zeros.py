#moving all zeros to end
#using two pointers

class SOlution:
    def move_0(self,arr):
        slow = 0
        for fast in range(len(arr)):
            if arr[fast] != 0:
                arr[slow], arr[fast] = arr[fast], arr[slow]
                slow += 1
        return arr    
    
    

x=SOlution()
arr = [1,2,0,3,0,1,3]
print(x.move_0(arr))