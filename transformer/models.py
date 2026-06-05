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
class MultiHeadAttention(nn.Module):
    def __init__(self,d_model=512,h=8,d_k=64):
        super().__init__()
        self.d_model=d_model
        self.h=h
        self.d_k=d_k
        self.Wk=nn.Linear(d_model,d_model,bias=False)
        self.Wq=nn.Linear(d_model,d_model,bias=False)
        self.Wv=nn.Linear(d_model,d_model,bias=False)
        self.Wo=nn.Linear(d_model,d_model,bias=False)
    def attention(self,Q,K,V,mask=None):
        #Q,K,V shape:3,8,5,64   3,8,5,64   3,8,5,64
        score=Q@K.transpose(2,3) #3,8,5,5
        score=score/math.sqrt(self.d_k)
        if mask!=None:
            score.masked_fill_(mask,-1e9)
        weight_attention=torch.softmax(score,-1)
        output=weight_attention@V
        return weight_attention,output
    def forward(self,q,k,v,mask): #q,k,v SHape: batch_size,seq_len,dim: 3,5,512,mask:3,1,1,5
        Q=self.Wq(q)
        K=self.Wk(k)
        V=self.Wv(v)
        self.d_k=x.size(-1) // self.h
        Q=Q.reshape(Q.size(0),Q.size(1),self.h,self.d_k).transpose(1,2) #3,5,8,64-->3,8,5,64
        K=K.reshape(K.size(0),K.size(1),self.h,self.d_k).transpose(1,2)#3,5,8,64-->3,8,5,64
        V=V.reshape(V.size(0),V.size(1),self.h,self.d_k).transpose(1,2)#3,5,8,64-->3,8,5,64
        weight_attention,output=self.attention(Q,K,V,mask) #output shape:3,8,5,64
        output=output.transpose(1,2).reshape(x.size(0),x.size(1),-1) #3,5,512
        output=self.Wo(output)
        return output
class LayerNormlization(nn.Module):
    def __init__(self,d_model=512,epsilon=1e-6):
        super().__init__()
        self.d_model=d_model
        self.epsilon=epsilon
        self.gamma=nn.Parameter(torch.ones(self.d_model))
        self.beta=nn.Parameter(torch.zeros(self.d_model))
    def forward(self,x): #3,5,512
        mean=torch.mean(x,dim=-1,keepdim=True)
        std=torch.std(x,dim=-1,keepdim=True)
        output=self.gamma * ((x-mean)/(std+self.epsilon)) +self.beta
        return output
class FeedForward(nn.Module):
    def __init__(self,d_model=512,d_ff=2048):
        super().__init__()
        self.lin1=nn.Linear(d_model,d_ff)  #512->2048
        self.lin2=nn.Linear(d_ff,d_model)  #2048->512
    def forward(self,x):
        x=torch.relu(self.lin1(x))
        output=self.lin2(x)
        return output
class ResidualConnection(nn.Module):
    def __init__(self):
        super().__init__()
        self.norm=LayerNormlization()
    def forward(self,x,sublayer):
        return self.norm(x+sublayer(x))
class EncoderBlock(nn.Module):
    def __init__(self):
        super().__init__()
        self.mha = MultiHeadAttention()
        self.ff = FeedForward()
        self.rc1 = ResidualConnection()
        self.rc2 = ResidualConnection()
    def forward(self,x,mask):
        x=self.rc1(x,lambda x:self.mha(x,x,x,mask))
        output=self.rc2(x, lambda x: self.ff(x))
        return output
class Encoder(nn.Module):
    def __init__(self,n=6):
        super().__init__()
        self.blocks=nn.ModuleList([EncoderBlock() for i in range(n)])
    def forward(self,x,mask):
        for block in self.blocks:
            x=block(x,mask)
        return x

class DecoderBlock(nn.Module):
    def __init__(self):
        super().__init__()
        self.mha = MultiHeadAttention() #mask multi-head attention
        self.crossmha = MultiHeadAttention() #mask multi-head attention
        self.ff = FeedForward()
        self.rc1 = ResidualConnection() #mask multi-head attention
        self.rc2 = ResidualConnection() #cross multi-head attention
        self.rc3 = ResidualConnection() #feed forward
    def forward(self,y,encoder_output,mask):
        y=self.rc1(y,lambda y:self.mha(y,y,y,mask))
        y=self.rc2(y,lambda y:self.crossmha(y,encoder_output,encoder_output,mask))
        output=self.rc3(y,lambda y:self.ff(y))
        return output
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
    x=torch.randint(1,9999,(3,5))
    x[0,3:5]=0
    x[1,4:5]=0
    x[2,2:5]=0
    mask=x==0 # mask:3,5
    mask=mask.unsqueeze(1).unsqueeze(1)
    x=IE(x)
    PE=PositionalEmbedding(1024,512)
    x=PE(x)
    y=x

    # print(x)
    encoder=Encoder()
    print(encoder)
    encoder_output=encoder(x,mask)
    print(encoder_output.shape)

    decoder=Decoder()
    decoder_output=decoder(y,encoder_output,mask)
    print(decoder_output)
    print(decoder)
    # block=EncoderBlock()
    # x=block(x,mask)
    # print(x.shape)
    # rc1=ResidualConnection()
    # rc2=ResidualConnection()
    # mha=MultiHeadAttention()
    # x=mha(x,mask)
    # rc1(x,lambda x:mha(x,mask))
    # norm=LayerNormlization()
    # x=norm(x)
    # ff=FeedForward()
    # x=ff(x)
    # rc2(x,lambda x:ff(x))
    # print(x)

