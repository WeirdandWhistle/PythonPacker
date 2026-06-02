packMap = {
    "uint8_t" : "*iter = [value];\niter++;\n",
    "uint32_t" : "get_uint32_bytes(iter, [value]);\niter += 4;\n",
    "unsigned char*" : "memcpy(iter, [value], [length]);\niter += [length]\n"
}
unpackMap = {
    "uint8_t" : "[value] = *iter;\niter++;\n",
    "uint32_t" : "[value] = get_uint32_num(iter);\niter += 4;\n",
    "unsigned char*" : "[value] = malloc([length]);\nmemcpy([value], iter, [length]);\niter += [length];\n"
}
lengthMap = {
    "uint8_t" : 1,
    "uint32_t" : 4,
    "unsigned char*" : "[length]"
}

file = open("base.h", "r")

ins = file.read()
file.close()

sep = "--- main ---"

a = ins.split(sep)[1].replace("\n","")

start = a.find("{")
start += 1

end = a.find("}")

structName = a.find(";",end)
temp = a[end+1:structName]
structName = temp.strip()
structNameLower = structName.lower();

struct = a[start:end]

entrys = struct.split(";")

for i in range(0, len(entrys)):
    entrys[i] = entrys[i].strip()
entrys.pop()

full = []

for e in entrys:
    sp = e.rfind(" ")
    type = e[0:sp]
    name = e[sp+1:]
    full.append([type, name])
    # print(f'type: "{type}", name: "{name}"')

# print(full)

unpackStr = f"""int unpack_{structName}({structName}* {structNameLower}, unsigned char* data){"{"}
unsigned char* iter = data;

"""

for entry in full:
    temp = unpackMap[entry[0]]
    temp = temp.replace("[value]", structNameLower + "->"+ entry[1]).replace("[length]", entry[1]+"_length")
    unpackStr += temp + "\n"

unpackStr += "return 0;\n}\n"

print(unpackStr)

packStr = f"""
int pack_{structName}(unsigned char* out, {structName}* {structNameLower}){"{"}
unsigned char iter = out;

"""

for entry in full:
    temp = packMap[entry[0]]
    temp = temp.replace("[value]", f"{structNameLower}->{entry[1]}").replace("[length]", f"{structNameLower}->{entry[1]}_length")
    packStr += temp + "\n"

packStr += "return 0;\n}"

print(packStr)