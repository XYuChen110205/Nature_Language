import torch
import torch.nn as nn
import math
class InputEmbedding(nn.Module):
    def __init__(self,vob_size,d_model=512):
        super().__init__()
        self.vob_size=vob_size
        self.d_model=d_model
        self.embedding=nn.Embedding(vob_size,d_model)
    def forward(self,x):
        # x shape: batch_size,seq_len
        return self.embedding(x)/math.sqrt(self.d_model)  #batch_size,seq_len,dim
class PositionalEmbedding(nn.Module):
    def __init__(self,seq_max_len=1024,d_model=512):
        super().__init__()
        self.seq_max_len=seq_max_len
        self.d_model=d_model
        pe=torch.zeros((self.seq_max_len,self.d_model),dtype=torch.float32)
        div_item=torch.arange(0,self.d_model,2)*(-1)*math.log(10000)/self.d_model
        pos=torch.arange(0,seq_max_len).reshape(seq_max_len,-1)
        pe[:,0:d_model:2]=torch.sin(pos*div_item) #1024*256
        pe[:,1:d_model:2]=torch.cos(pos*div_item) #1024*256
        self.register_buffer("pe",pe.unsqueeze(0)) #pe shape:1*1024*512
    def forward(self,x): #x shape: #3,5,512
        return x+self.pe[:,0:x.size(1),:].requires_grad_(False)
    







"""
104

"""

class DecoderBlock(nn.Module):
    def __init__(self):
        super().__init__()
        self.mha=MultiHeadAttetion()#mask multi-head attention
        self.corssmha=MultiHeadAttention()#mask multi-head
        self.ff=Feedforward()
        self.rc1.ResidualConnection()#mask multi-head attention
        self.rc2.ResidualConnection()#cross multi-head attention
        self.rc3.ResidualConnection()#feed forward

    
    def forward(self,y,encoder_output,mask):
        
        y=self.rc1.(y,lambda y:self:self.mha(y,y,y,mask))
        self.rc2(y,lambda y:self.crossmha(y,encoder_output,encoder_output,mask))#Q,K,V,Q位quest右边，V来自左边知识，K位左边回答，kq顺序无所谓，因为是权重相乘，qk=kq
        #pass
        output=self.rc3(y,lambda y:self.ff(y))
        return output
    #搭建decoder

class Decoder(nn.Module):
    def __init__(self,n=6):
        super().__init__()
        self.blocks=nn.ModuleList([DecoderBlock() for i in range(n)])
    def forward(self,y,encoder_output,mask):
        for block in self.blocks:
            y=block(y,encoder_output,mask)
        return y



if __name__ == '__main__':
    IE=InputEmbedding(10000,512)
    x=torch.randint(0,9999,(3,5))
    x=IE(x)
    PE=PositionalEmbedding(1024,512)
    x=PE(x)
    # print(x)
    #测试有x而没有y，所以
    #其次测试时候应该尽量保持代码简单，参数一致？

    y=x#参数shape一致
    
    encoder=Encoder()
    print(Encoder)
    encoder_output=encoder(x,mask)
    print(encoder_output.shape)

    decoder=Decoder()
    decoder_output=decoder(y,encoder_output,mask)
    print(decoder_output)
    print(decoder)
    

