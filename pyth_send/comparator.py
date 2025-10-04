import io
from vcd.reader import TokenKind, tokenize


def comparator(vcd_file1, vcd_file2, n_steps):
    vcd1 = open(vcd_file1, "rb")
    vcd2 = open(vcd_file2, "rb")
    tokens1 = tokenize(io.BytesIO(vcd1.read()))
    tokens2 = tokenize(io.BytesIO(vcd2.read()))
    token1 = next(tokens1)
    token2 = next(tokens2)
    while((token1.kind != TokenKind.CHANGE_TIME) or (token2.kind != TokenKind.CHANGE_TIME)):
        if(token1.kind != TokenKind.CHANGE_TIME):
            
            token1 = next(tokens1)
        if(token2.kind != TokenKind.CHANGE_TIME):
            token2 = next(tokens2)
     
    indic = 1
    ex1 = 0
    ex2 = 0
    n = 0
    while (indic == 1) and (n<n_steps):
        if(token1.kind == TokenKind.CHANGE_TIME):
            n = n+1
        if  (sravn(token1, token2) == 0):#(token1!=token2):
            
            indic = 0
            print(token1,token2)
            return False
        try:
            
            token1 = next(tokens1)
        
        except StopIteration:
            ex1 = 1
        
            
        try:
            token2 = next(tokens2)
            
        except StopIteration:
            
            ex2 = 1
        
        if(ex1!= ex2):
            indic = 1
            
        if(ex1 == ex2) and (ex1 == 1):
            break
    
    if indic == 0:
        print(token1,token2)
        return False
    else:
        return True


def sravn(token1, token2):
    if token1.kind != token2.kind:
        return  False
    if token1.kind == TokenKind.CHANGE_TIME:
        if(token1.data == token2.data):
            return 1
        else:
            return 0
        
    if token1.kind == TokenKind.CHANGE_SCALAR:
        if token1.data.id_code != token2.data.id_code:
            return 0
        if token1.data.value != token2.data.value:
            return 0
        
        return 1
    if token1.kind == token2.kind:
        return 1
    else:
        return 0

    




def make_json(json_file_adress, vcd_file_adress, group_length, timeout):
    import io
    from vcd.reader import TokenKind, tokenize
    vcd_file = vcd_file_adress
    vcd =open(vcd_file, "rb")
    tokens = tokenize(io.BytesIO(vcd.read()))
    token = next(tokens)
    outputs = {}
    overall_size = 0
    var_struct ={}
    while((token.kind != TokenKind.CHANGE_TIME)):
        if(token.kind == TokenKind.SCOPE):
            cell_name = token.data.ident
            var_struct[cell_name] ={}
            
        if(token.kind == TokenKind.TIMESCALE):
            val = token.data.magnitude.value
            un = token.data.unit.value
            units = str(val)+" " + str(un)
            
        if(token.kind == TokenKind.VAR):
            var_struct[cell_name][token.data.reference] = token.data.size
            outputs[token.data.reference] = token.data.size 

            overall_size = overall_size+int(token.data.size)
        
        token = next(tokens)
    if(overall_size%8!=0):
        overall_size = overall_size +(8 - overall_size%8)
    size_of_packet = int(overall_size/8)
    if(size_of_packet%4!=0):
        size_of_packet = size_of_packet +(4-size_of_packet%4)
    n_steps = 0
    while(True):
        try:
            token = next(tokens)
        except StopIteration:
            break
        if(token.kind == TokenKind.CHANGE_TIME):
            n_steps = n_steps +1
           


    import json
    struct_json ={}
    struct_json["n_steps"] =n_steps
    struct_json["packet_size"] =size_of_packet
    struct_json["timescale"] = units
    struct_json["group_length"] =group_length
    struct_json["timeout"] =timeout
    struct_json["cleaning_timeout"] = 1
    struct_json["outputs"] = outputs
    json_file = json_file_adress
    with open(json_file, "w") as write_file:
        json.dump(struct_json, write_file, indent = 4)




    