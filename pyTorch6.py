# # # import torch.nn as nn

# # # class MyModel(nn.Module):

# # #     def __init__(self):
# # #         super().__init__()

# # #     def forward(self, x):
# # #         return x

# # import torch 
# # import torch.nn as nn
# # class SimpleNN(nn.Module):
# #     def __init__(self):
# #         super().__init__()
        
# #         self.fc=nn.Linear(4,2)
    
# #     def forward(self,x):
# #         return self.fc(x)
    
# # model  = SimpleNN()
# # print(model)

# import torch 
# import torch.nn as nn
# class MLP(nn.Module):

#     def __init__(self):
#         super().__init__()

#         self.fc1 = nn.Linear(4,16)
#         self.relu = nn.ReLU()
#         self.fc2 = nn.Linear(16,2)

#     def forward(self,x):

#         x = self.fc1(x)

#         x = self.relu(x)

#         x = self.fc2(x)

#         return x

# model = MLP()

import torch 
import torch.nn as nn
loss_fn=nn.MSELoss()
loss1=nn.L1Loss()
loss_fn1 = nn.SmoothL1Loss()
pred=torch.tensor([2.5,4.0,6.0])
target=torch.tensor([3.0,5.0,7.0])
loss=loss_fn(pred,target)
loss11=loss1(pred,target)
print(loss_fn1(pred, target))
print(loss)
print(loss11)