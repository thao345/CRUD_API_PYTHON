def sum(a,b):
    return a+b

# print("xin chao")

'''if __name__ == '__main__': Code bên trong chỉ chạy khi file được chạy trực tiếp
Không chạy khi file bị import'''
# hàm có thể có nhiều return , nhưng gặp return đầu tiên sẽ end hàm
# có thể để index là giá trị âm, nhưng phải start là -1. Vd [a,b,c] => a[0] = a nhưng a[-1] = c, ko có a[-0]
class Test:
    def show(self):
        print(self)
if __name__ == '__main__':
    #code
    t = Test()
    t.show()
