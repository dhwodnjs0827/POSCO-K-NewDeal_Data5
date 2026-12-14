import os

cmd = os.getcwd()
print(cmd)

listdir = os.listdir("/Users/ojw/DataAnalysis5th")
print(listdir)

fw = open("/Users/ojw/DataAnalysis5th/test.txt", 'w', encoding='utf-8')
fw.write("안녕하세요\n")
if fw:
    fw.close()

fw = open("/Users/ojw/DataAnalysis5th/test1.txt", 'w', encoding='utf-8')
fw.write("안녕하세요\n")
fw.write("안녕하세요\n")
if fw:
    fw.close()

fw = open("/Users/ojw/DataAnalysis5th/test1.txt", 'a', encoding='utf-8')
fw.write("hello\n")
if fw:
    fw.close()

fr = fw = open("/Users/ojw/DataAnalysis5th/test1.txt", 'r', encoding='utf-8')
if fr:
    fr.close()