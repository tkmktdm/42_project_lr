typedef struct  s_point
{
	int           x;
    int           y;
}               t_point;

void fill(char **tab, t_point size, int x, int y, char c) {
	if (x < 0 || y < 0 || size.x <= x || size.y <= y) {
		return;
	}
	if (tab[y][x] == c) {
		// check point
		tab[y][x] = 'F';
		fill(tab, size, x+1, y, c);
		fill(tab, size, x-1, y, c);
		fill(tab, size, x, y+1, c);
		fill(tab, size, x, y-1, c);
	}}

void  flood_fill(char **tab, t_point size, t_point begin) {
	char c;
	c = tab[begin.y][begin.x];
	if (c == 'F')
		return;
	fill(tab, size, begin.x, begin.y, c);
}
