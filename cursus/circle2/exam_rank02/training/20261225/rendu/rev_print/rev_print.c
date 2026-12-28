#include<unistd.h>
// #include<stdio.h>
int ft_strlen(char *str) {
	int i = 0;
	while(str[i])
		i++;
	return i;
}

int main (int ac, char **av) {
	int count = 0;
	if (ac == 2) {
		count = ft_strlen(av[1]) - 1;
		while(count >= 0) {
			write(1, &av[1][count], 1);
			count--;
		}
	}
	write(1, "\n", 1);
	return 0;
}
