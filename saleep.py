#include <stdio.h>
#include <math.h>

double mySqrt(double num) {
    if (num == 0) return 0;
    if (num < 0) return -1;  // บ่งบอกว่าไม่สามารถคำนวณได้
    
    double x = num;          // ค่าประมาณเริ่มต้น
    double epsilon = 0.00001; // ความแม่นยำที่ต้องการ
    
    while (1) {
        double nextX = (x + num / x) / 2.0;  // สูตร: x_{n+1} = (x_n + num/x_n) / 2
        
        if (fabs(nextX - x) < epsilon) {
            break;
        }
        x = nextX;
    }
    
    return x;
}

int main() {
    double num;
    
    printf("กรุณาใส่ตัวเลข: ");
    scanf("%lf", &num);
    
    double result = mySqrt(num);
    
    if (result < 0) {
        printf("ไม่สามารถคำนวณรากที่สองของจำนวนลบได้\n");
    } else {
        printf("รากที่สองของ %.4lf คือ %.6lf\n", num, result);
    }
    
    return 0;
}
