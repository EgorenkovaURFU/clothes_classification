from torchvision.datasets import ImageFolder
from torch.utils.data import random_split


datasets_path = 'clothes_dataset'
dataset = ImageFolder(datasets_path)


train_dataset, val_dataset = random_split(dataset, [0.8, 0.2])

