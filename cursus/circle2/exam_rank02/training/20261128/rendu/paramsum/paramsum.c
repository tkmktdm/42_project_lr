#include<unistd.h>
#include<stdio.h>

void s(int a) {
	char c;
	if (a < 10) {
		c = a+'0';
		write(1, &c, 1);
	} else {
		s(a/10);
		c = a%10+'0';
		write(1, &c, 1);
	}
	return;
}

int main (int ac, char **av) {
	(void)av;
	int i = ac-1;
	s(i);
	write(1, "\n", 1);
	return 0;
}

// 6%10=6
// 16%10=6, 10
// 10>=x ->x
// 10<x 16/10=1, 6%10=6
// 160/10=16, 16/10=1, 6%10=6
