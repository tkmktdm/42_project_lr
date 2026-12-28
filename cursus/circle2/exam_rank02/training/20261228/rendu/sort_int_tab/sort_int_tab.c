// 回答
void sort_int_tab(int *tab, unsigned int size) {
	unsigned int i = 0;
	int tmp;
	while(i + 1 < size) {
		if (tab[i] > tab[i+1]) {
			tmp = tab[i];
			tab[i] = tab[i+1];
			tab[i+1] = tmp;
			i = 0;
		}
		else
			i++;
	}
}


// #include<stdio.h>
// void sort_int_tab(int *tab, unsigned int size) {
// 	unsigned int i = 0;
// 	unsigned int tmp;
// 	// if (tab[0])
// 	while(i + 1 < size) {
// 		unsigned int j = 0;
// 		while(j < size) {
// 			if (tab[j] > tab[i]) {
// 				tmp = tab[i];
// 				 tab[i] = tab[j];
// 				tab[j] = tmp;
// 			}
// 			j++;
// 		}
// 		i++;
// 	}
// }

// #include<stdio.h>
// int main() {
// 	int tab[3];
// 	unsigned int size;
// 	int i = 0;
// 	size = 3;
// 	tab[0] = 2;
// 	tab[1] = 3;
// 	tab[2] = 1;
// 	// int tab = [2,3,1];
// 	sort_int_tab(tab, size);
// 	while(i != 3) {
// 		printf("%d\n", tab[i]);
// 		i++;
// 	}
// 	// printf("%d\n", i);
// 	return 0;
// }
