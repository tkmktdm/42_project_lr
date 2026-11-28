unsigned int    lcm(unsigned int a, unsigned int b) {
	unsigned int n;
	if (a == 0 || b == 0)
		return 0;
	n = a;
	if (b > a)
		n = b;
	while(n%a != 0 || n%b != 0)
		n++;
	return n;
}
// a=3, b=5

// #include<stdio.h>
// int main () {
// 	unsigned int a;
// 	unsigned int b;
// 	a = 3;
// 	b = 5;
// 	printf("%d", lcm(a, b));
// 	return 0;
// }

/**
訳文
二つの整数値が渡されるからLCMで計算して値を返せ
LMCは2つの０以外の数字の小さい？の間の数を渡す
掛け算をして
HCFというものを使う
x*yは絶対値になる
一つの数がNULLなら０を返す
*/
