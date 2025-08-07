import json
#读取文件
def  json_read(data_name):
    with open(data_name,'r',encoding='utf-8') as f:
        datas = json.load(f)
        arr = []
        for data in datas.values():
            arr.append((data['username'], data['password'],data['success']))
        return arr




