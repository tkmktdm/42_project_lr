#include<unistd.h>

void put_nbr(int n) {
	char c;
	if (n >= 10)
		put_nbr(n/10);
	c = n % 10 + '0';
	write(1,&c,1);
}

int ft_atoi(char *s) {
	int sign = 1;
	int res = 0;
	while(*s == ' ' || (*s >= 9 && *s <= 13))
		s++;
	if (*s == '-' || *s == '+') {
		if(*s == '-')
			sign = -1;
		s++;
	}
	while(*s >= '0' && *s <= '9') {
		res = res * 10 + (*s - '0');
		s++;
	}
	return (res * sign);
}

void solve(char *s) {
	int n = ft_atoi(s);
	int i = 1;
	while(i <= 9) {
		put_nbr(i);
		write(1," x ",3);
		put_nbr(n);
		write(1," = ",3);
		put_nbr(n*i);
		if (i != 9)
			write(1,"\n",1);
		i++;
	}
}

int main(int ac, char **av) {
	if (ac == 2) {
		solve(av[1]);
	}
	write(1, "\n", 1);
	return 0;
}
