# sort_int_tab（function）

## 問題文

```
Assignment name  : sort_int_tab
Expected files   : sort_int_tab.c
Allowed functions: None
--------------------------------------------------------------------------------

Write a function that sorts an array of int of the given size in ascending
order, in place. Duplicate values are kept.

Your function must be declared as follows:

void	sort_int_tab(int *tab, unsigned int size);
```

### 日本語訳

指定された大きさの int の配列を、その場で小さい順に並べる関数を書け。同じ値は残す。

## 解答

`void sort_int_tab(int *tab, unsigned int size);` — 昇順に並べる（同じ値があってもよい）。

```c
void	sort_int_tab(int *tab, unsigned int size)
{
	unsigned int i = 0;
	int tmp;

	while (i + 1 < size)
	{
		if (tab[i] > tab[i + 1])
		{
			tmp = tab[i];
			tab[i] = tab[i + 1];
			tab[i + 1] = tmp;
			i = 0;
		}
		else
			i++;
	}
}
```

`size` は unsigned なので `size - 1` を使わない書き方にする（size が 0 だと巨大な数になる）。

## 解説

**考え方：** 隣どうしを見て、逆なら入れ替えて最初に戻る。合っていれば進む。

`{3, 1, 2}` のとき：

| 今の並び | 見る2つ | すること |
|---|---|---|
| 3 1 2 | 3 と 1 | 逆 → 入れ替えて `i = 0` |
| 1 3 2 | 1 と 3 | 合っている → `i++` |
| 1 3 2 | 3 と 2 | 逆 → 入れ替えて `i = 0` |
| 1 2 3 | 1 と 2 | 合っている → `i++` |
| 1 2 3 | 2 と 3 | 合っている → `i++` で終わり |

**なんで？**

- **最初に戻るのは？** 前に来た数が、さらに前の数より小さいかもしれないから
- **これで全部並ぶのは？** 最後まで行けるのは、隣どうしが1か所も逆でないときだけ。つまり全部小さい順
- **`i + 1 < size` は？** `tab[i + 1]` を見るから。`i < size` だと配列の外を見てしまう
- **`tmp` は？** 上書きで消える数を、先によけておく箱
