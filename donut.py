import os
import time
import decimal
from math import cos,sin
os.system("")

ESC_1 = "\x1b[2J"
ESC_2 = "\x1b[H"

COLUMNS = 80
ROWS = 23

#THETA_INC = 0.07
THETA_INC = (COLUMNS-1)/1000
#PHI_INC = 0.02
PHI_INC = (ROWS-1)/1000

def frange(x,y,jmp):
    while x<y:
        yield x
        x+=jmp

def main():
    A=0
    B=0
    #print(ESC_1)
    while True:
        #z_buffer=[0 for i in range(7040)]
        b=[' ' for _ in range(ROWS*COLUMNS)]
        z_buffer=[0 for _ in range(len(b))]
        for theta in range(0,628,int(THETA_INC*100)):
        #for theta in frange(0,6.28,decimal.Decimal("0.07")):
            theta/=100
            cos_theta=cos(theta)
            sin_theta=sin(theta)
            for i in range(0,628,int(PHI_INC*100)):
                #for i in frange(0,6.28,decimal.Decimal("0.02")):
                i/=100
                sin_phi=sin(i)
                cos_phi=cos(i)
                e=sin(A)
                g=cos(A)
                h=cos_theta+2
                D=1/(sin_phi*h*e+sin_theta*g+5)
                m=cos(B)
                n=sin(B)
                t=sin_phi*h*g-sin_theta*e

                x=0|int(40+30*D*(cos_phi*h*m-t*n))
                y=0|int(12+15*D*(cos_phi*h*n+t*m))
                o=int(x+COLUMNS*y)
                N=0|int(8*((sin_theta*e-sin_phi*cos_theta*g)*m-sin_phi*cos_theta*e-sin_theta*g-cos_phi*cos_theta*n))

                if y<ROWS and y>0 and x>0 and x<COLUMNS and D>z_buffer[o]:
                    z_buffer[o] = D
                    b[o] = ".,-~:;=!*#$@"[int(N) if N>0 else 0]

        print(ESC_2)
        for k in range(0,len(b)):
            print(b[k] if k%COLUMNS else "\n",end="")
            A+=THETA_INC
            B+=PHI_INC
        time.sleep(0.1)

if __name__ == "__main__":
        main()
