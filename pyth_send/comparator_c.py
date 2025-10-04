import io
from vcd.reader import TokenKind, tokenize


def comparator_c(vcd_file1, vcd_file2, n_steps):
    vcd1 = open(vcd_file1, "rb")
    vcd2 = open(vcd_file2, "rb")
    tokens1 = tokenize(io.BytesIO(vcd1.read()))
    tokens2 = tokenize(io.BytesIO(vcd2.read()))
    token1 = next(tokens1)
    token2 = next(tokens2)
    while((token1.kind!=TokenKind.VAR) or (token2.kind!=TokenKind.VAR)):
        if(token1.kind != TokenKind.VAR):
            
            token1 = next(tokens1)
        if(token2.kind != TokenKind.VAR):
            token2 = next(tokens2)
    keys_names1 ={}
    keys_names2 = {}
    names_keys1 ={}
    names_keys2 = {}

    while(token1.kind ==TokenKind.VAR):
        keys_names1[token1.data.id_code] =token1.data.reference
        names_keys1[token1.data.reference] = token1.data.id_code
        token1 = next(tokens1)

    while(token2.kind ==TokenKind.VAR):
        keys_names2[token2.data.id_code] =token2.data.reference
        names_keys2[token2.data.reference] = token2.data.id_code
        token2 = next(tokens2)
    

    while((token1.kind != TokenKind.CHANGE_TIME) or (token2.kind != TokenKind.CHANGE_TIME)):
        if(token1.kind != TokenKind.CHANGE_TIME):
            
            token1 = next(tokens1)
        if(token2.kind != TokenKind.CHANGE_TIME):
            token2 = next(tokens2)

    token1 = next(tokens1)
    token2 = next(tokens2)

    token1 = next(tokens1)
    token2 = next(tokens2)
    values1 = {}
    values2 = {}

    while((token1.kind != TokenKind.CHANGE_TIME) or (token2.kind != TokenKind.CHANGE_TIME)):
        if(token1.kind != TokenKind.CHANGE_TIME):
            if (token1.kind == TokenKind.CHANGE_SCALAR) or (token1.kind == TokenKind.CHANGE_VECTOR):
               values1[token1.data.id_code] =str(token1.data.value)
            token1 = next(tokens1)
        if(token2.kind != TokenKind.CHANGE_TIME):
            if (token2.kind == TokenKind.CHANGE_SCALAR) or (token2.kind == TokenKind.CHANGE_VECTOR):
               values2[token2.data.id_code] = str(token2.data.value)
            token2 = next(tokens2)    

    for el in values1:
        name =  keys_names1[el]
        id_code2 = names_keys2[name]
        if id_code2 in values2:
            if(values2[id_code2]!=values1[el]):
                print(values2[id_code2], id_code2)
                print(values1[el], el)
                return False
        else:
            print(id_code2)
            return False

    indic = 1
    ex1 = 0
    ex2 = 0
    n = 0
    while (indic == 1) and (n<n_steps-1):
        if(token1.kind == TokenKind.CHANGE_TIME):
            n = n+1
        if  (sravn(token1, token2,names_keys1,names_keys2) == 0):#(token1!=token2):
            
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


def sravn(token1, token2,names_keys1, names_keys2):
    if token1.kind != token2.kind:
        if((token1.kind != TokenKind.CHANGE_SCALAR) and (token1.kind !=TokenKind.CHANGE_VECTOR)) or ((token2.kind != TokenKind.CHANGE_SCALAR) and (token2.kind !=TokenKind.CHANGE_VECTOR)): 
           print("first")
           return  False
        
    if token1.kind == TokenKind.CHANGE_TIME:
        if(token1.data == token2.data):
            
            return 1
        else:
            return 0
        
    if (token1.kind == TokenKind.CHANGE_SCALAR) or(token1.kind ==TokenKind.CHANGE_VECTOR):
        #if token1.data.id_code != token2.data.id_code:
            #return 0
        #print("ok",names_keys1[token1.data.id_code], token1.data.value)
        #print(names_keys2[token2.data.id_code], token2.data.value)
       # print(token1.data.value, " ", token2.data.value)
        #print(names_keys1[token1.data.id_code], " ", names_keys2[token2.data.id_code])

        if str(token1.data.value) != str(token2.data.value):
            print("second")
            return 0
        
        return 1
    if token1.kind == token2.kind:
        return 1
    else:
        print("third")
        return 0

    