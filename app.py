import gradio as gr
import spaces  
import torch
from fastai.vision.all import *

def is_cat(x): 
    return x[0].isupper()

learn = load_learner('model.pkl')

categories = ('Dog', 'Cat')

@spaces.GPU
def classify_image(img):
    pred, idx, probs = learn.predict(img)
    return dict(zip(categories, map(float, probs)))

image = gr.Image()
label = gr.Label()


intf = gr.Interface(fn=classify_image, inputs=image, outputs=label)
intf.launch()