void	ft_swap(int *a, int *b) {
	int tmp;
	tmp = *a;
	*a = *b;
	*b = tmp;
}

// #include<stdio.h>
// int main (void) {
// 	int a,b;
// 	a = 10;
// 	b = 20;
// 	ft_swap(&a,&b);
// 	printf("%d\n", a);
// 	printf("%d\n", b);
// 	return 0;
// }
