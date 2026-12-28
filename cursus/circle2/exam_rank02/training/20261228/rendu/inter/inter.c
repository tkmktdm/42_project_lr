#include<unistd.h>

void solve(char *s1, char *s2) {
	int in_s2[256] = {0};
	unsigned char c;
	int i = 0;

	while(s2[i]) {
		c = s2[i];
		in_s2[c] = 1;
		i++;
	}
	i = 0;
	while(s1[i]) {
		c = s1[i];
		if (in_s2[c] == 1) {
			write(1, &c, 1);
			in_s2[c] = 0;
		}
		i++;
	}
}

int main (int ac, char **av) {
	if (ac == 3) {
		solve(av[1], av[2]);
	}
	write(1,"\n",1);
	return 0;
}
// #include<unistd.h>

// void solve(char *s1, char *s2) {
// 	int in_s2[256] = {0};
// 	unsigned char c;
// 	int i = 0;
// 	while(s2[i]) {
// 		c = s2[i];
// 		in_s2[c] = 1
// 		i++;
// 	}
// 	i = 0;
// 	while(s1[i]) {
// 		if (in_s2[c] == s1[i]) {
// 			write(1, &s1[i], 1);
// 			in_s2[c] = 0;
// 		}
// 		i++;
// 	}
// }

// int main (int ac, char **av) {
// 	if (ac == 3) {
// 		solve(av[1], av[2]);
// 	}
// 	write(1,"\n",1);
// 	return 0;
// }
