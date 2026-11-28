# flood_fill（function）

## 問題文

```
Assignment name  : flood_fill
Expected files   : flood_fill.c
Allowed functions: None
--------------------------------------------------------------------------------

Write a function that takes a 2D array of characters, its size, and a starting
point. It replaces the character at the starting point, and every connected
cell containing the same character, with 'F'.

Cells are connected only horizontally and vertically, not diagonally.

The following structure is used (define it in your file if no header is given):

typedef struct s_point
{
    int x;
    int y;
}   t_point;

Your function must be declared as follows:

void	flood_fill(char **tab, t_point size, t_point begin);
```

### 日本語訳

文字の2次元配列・その大きさ・開始位置を受け取る関数を書け。開始位置の文字と、そこにつながっている同じ文字のマスをすべて 'F' に置き換える。

つながりは上下左右だけで、斜めは含まない。

構造体 t_point（x と y を持つ）を使う。ヘッダが渡されない場合もあるので、ファイルの中で自分で定義しておくと安全。

## 解答

`void flood_fill(char **tab, t_point size, t_point begin);`
begin と同じ文字でつながっている領域（上下左右のみ。斜めは含まない）を `'F'` で塗る。

`t_point.h`（渡される）:

```c
typedef struct s_point
{
	int	x;
	int	y;
}	t_point;
```

```c
typedef struct s_point
{
	int	x;
	int	y;
}	t_point;

void	fill(char **tab, t_point size, int x, int y, char target)
{
	if (x < 0 || y < 0 || x >= size.x || y >= size.y)
		return ;
	if (tab[y][x] != target)
		return ;
	tab[y][x] = 'F';
	fill(tab, size, x + 1, y, target);
	fill(tab, size, x - 1, y, target);
	fill(tab, size, x, y + 1, target);
	fill(tab, size, x, y - 1, target);
}

void	flood_fill(char **tab, t_point size, t_point begin)
{
	char	target;

	target = tab[begin.y][begin.x];
	if (target == 'F')
		return ;
	fill(tab, size, begin.x, begin.y, target);
}
```

- `tab[y][x]` の順番（行が y）を間違えやすい
- `target == 'F'` のときは何もしない。塗った場所がまた target に見えて無限に再帰するのを防ぐため
