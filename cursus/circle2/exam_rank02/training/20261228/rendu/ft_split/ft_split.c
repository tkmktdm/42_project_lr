#include<stdlib.h>

int is_sp(char c) {
	return (c == ' ' || c == '\t' || c == '\n');
}

int count_word(char *s) {
	int i = 0;
	int n = 0;
	while(s[i]) {
		if (is_sp(s[i]))
			i++;
		else {
			n++;
			while(s[i] && !is_sp(s[i]))
				i++;
		}
	}

	return n;
}

char *dub_word(char *s) {
	char *res;
	int i = 0;
	while(s[i] && !is_sp(s[i]))
		i++;
	res = malloc(i + 1);
	if (!res)
		return NULL;
	// check point
	i = 0;
	while(s[i] && !is_sp(s[i])) {
		res[i] = s[i];
		i++;
	}
	// check point
	res[i] = '\0';
	return res;
}

char    **ft_split(char *str) {
	int i = 0;
	int w = 0;
	char **res;
	// check point
	res = malloc(sizeof(char *) * (count_word(str) + 1));
	if (!res)
		return NULL;
	while(str[i]) {
		if (is_sp(str[i]))
			i++;
		else {
			// check point
			res[w] = dub_word(&str[i]);
			w++;
			while(str[i] && !is_sp(str[i]))
				i++;
		}
	}
	// check point
	res[w] = NULL;
	return res;
}

// #include<stdlib.h>
// int is_sp(char c) {
// 	return (c == ' ' || c == '\t' || c == '\n');
// }

// int count_word(char *s) {
// 	int i = 0;
// 	int n = 0;
// 	while(s[i]) {
// 		if (is_sp(s[i]))
// 			i++;
// 		else {
// 			n++;
// 			while(s[i] && !is_sp(s[i]))
// 				i++;
// 		}
// 	}

// 	return n;
// }

// char *dub_word(char *s) {
// 	char *res;
// 	int i = 0;
// 	int n = 0;
// 	while(s[i] && !is_sp(s[i]))
// 		i++;
// 	res = malloc(i + 1);
// 	if (!res)
// 		return NULL;
// 	while(s[i]) {
// 		if (is_sp(s[i]))
// 			i++;
// 		else {
// 			while(s[i] && !is_sp(s[i])) {
// 				res[n] =s[i];
// 				i++;
// 				n++;
// 			}
// 		}
// 		i++;
// 	}
// 	res[i] = '\0';
// 	return res;
// }

// char    **ft_split(char *str) {
// 	int i = 0;
// 	int w = 0;
// 	char **res;
// 	res = malloc(sizeof(char *) * (count_word(str) + 1));
// 	if (!res)
// 		return NULL;
// 	while(str[i]) {
// 		if (is_sp(str[i]))
// 			i++;
// 		else {
// 			res[w] = dub_word(&str[i]);
// 			w++;
// 			while(str[i] && !is_sp(str[i]))
// 				i++;
// 		}
// 	}
// 	res[w] = '\n';
// 	return res;
// }
