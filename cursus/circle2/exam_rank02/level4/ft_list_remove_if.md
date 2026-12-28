# ft_list_remove_if（function / free）

## 問題文

```
Assignment name  : ft_list_remove_if
Expected files   : ft_list_remove_if.c
Allowed functions: free
--------------------------------------------------------------------------------

Write a function that removes from the list every element whose data is equal
to data_ref, and frees it.

cmp takes two void * and returns 0 when they are equal.

The following header is provided (ft_list.h):

typedef struct s_list
{
    struct s_list   *next;
    void            *data;
}   t_list;

Your function must be declared as follows:

void	ft_list_remove_if(t_list **begin_list, void *data_ref, int (*cmp)());
```

### 日本語訳

リストから、data が data_ref と等しい要素をすべて取り除き、free する関数を書け。

cmp は void * を2つ受け取り、等しいときに 0 を返す。

構造体は ft_list.h で与えられる（next と data を持つ）。

## 解答

`void ft_list_remove_if(t_list **begin_list, void *data_ref, int (*cmp)());`
`cmp(data, data_ref) == 0` の要素をリストから外して free する。

```c
#include <stdlib.h>
#include "ft_list.h"

void	ft_list_remove_if(t_list **begin_list, void *data_ref, int (*cmp)(void *, void *))
{
	t_list *cur = *begin_list;

	if (cur == NULL)
		return ;
	if (cmp(cur->data, data_ref) == 0)
	{
		*begin_list = cur->next;
		free(cur);
		ft_list_remove_if(begin_list, data_ref, cmp);
	}
	else
		ft_list_remove_if(&cur->next, data_ref, cmp);
}
```

> subject のプロトタイプは `int (*cmp)()` だが、そのまま書くと新しいコンパイラでは
> `cmp(cur->data, data_ref)` の呼び出しが `-Wdeprecated-non-prototype` エラーになる。
> **`int (*cmp)(void *, void *)` と型をはっきり書けば、ヘッダの `()` と矛盾せず、どの環境でも通る**（模範解答もこの形）。

ダブルポインタを再帰で渡すと、「先頭を消す場合」と「途中を消す場合」を同じように書ける。

## 解説

**考え方：** 今の箱を見る。同じなら消して、**同じ場所をもう一度**見る。違えば次の場所へ。

`5 → 3 → 5 → NULL` から 5 を消すとき：

| 今の場所にある箱 | すること | リスト |
|---|---|---|
| 5 | 消す → 同じ場所をもう一度 | `3 → 5` |
| 3 | 残す → 次の場所へ | `3 → 5` |
| 5 | 消す → 同じ場所をもう一度 | `3` |
| NULL | 終わり | `3` |

**なんで？**

- **`t_list **` と * が2つなのは？** 先頭の箱を消すと、「リストの始まり」が変わる。呼んだ側の変数を書き換えるために、その変数の場所を受け取る
- **`&cur->next` は？** 「次の箱を指している矢印」の場所。ここを書き換えると、間の箱を外せる
- **消したあと進まないのは？** 次の箱が同じ場所に繰り上がってくるから。進むと1つ見逃す
- **`free` の前に `*begin_list = cur->next;` なのは？** 先に free すると、次の箱がどこにあるか読めなくなるから
- **`cmp` が 0 なら同じ？** そう。strcmp と同じで、0 が「同じ」
