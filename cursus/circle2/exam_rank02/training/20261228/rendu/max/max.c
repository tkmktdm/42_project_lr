int		max(int* tab, unsigned int len) {
	int i = 0;
	if (len == 0)
		return 0;
	int m = tab[i];
	while(len != 0) {
		if (tab[i] > m)
			m = tab[i];
		i++;
		len--;
	}
	return m;
}
