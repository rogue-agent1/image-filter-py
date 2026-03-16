#!/usr/bin/env python3
"""Image filters on raw pixel grids: blur, sharpen, edge detect, emboss."""
import sys

def convolve(img,kernel):
    h,w=len(img),len(img[0]);kh,kw=len(kernel),len(kernel[0])
    ph,pw=kh//2,kw//2;out=[[0]*w for _ in range(h)]
    for y in range(h):
        for x in range(w):
            s=0
            for ky in range(kh):
                for kx in range(kw):
                    ny,nx=y+ky-ph,x+kx-pw
                    if 0<=ny<h and 0<=nx<w:s+=img[ny][nx]*kernel[ky][kx]
            out[y][x]=max(0,min(255,int(s)))
    return out

BLUR=[[1/9]*3]*3
SHARPEN=[[0,-1,0],[-1,5,-1],[0,-1,0]]
EDGE=[[-1,-1,-1],[-1,8,-1],[-1,-1,-1]]
EMBOSS=[[-2,-1,0],[-1,1,1],[0,1,2]]
SOBEL_X=[[-1,0,1],[-2,0,2],[-1,0,1]]
SOBEL_Y=[[-1,-2,-1],[0,0,0],[1,2,1]]

def main():
    if len(sys.argv)>1 and sys.argv[1]=="--test":
        img=[[100]*5 for _ in range(5)]
        blurred=convolve(img,BLUR)
        assert all(abs(blurred[2][2]-100)<2 for _ in [0])  # uniform → same
        # Edge on uniform → 0
        edged=convolve(img,EDGE)
        assert edged[2][2]==0
        # Edge on step function
        step=[[0]*5 for _ in range(5)]
        for y in range(5):
            for x in range(3,5):step[y][x]=255
        edged2=convolve(step,EDGE)
        assert edged2[2][2]!=0 or edged2[2][3]!=0  # edge detected
        assert len(convolve([[1,2],[3,4]],[[1]]))==2
        print("All tests passed!")
    else:
        img=[[i*25+j*10 for j in range(5)]for i in range(5)]
        print(f"Original center: {img[2][2]}")
        print(f"Blurred center: {convolve(img,BLUR)[2][2]}")
if __name__=="__main__":main()
