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

void	ft_list_remove_if(t_list **begin_list, void *data_ref,
		int (*cmp)(void *, void *))
{
	t_list	*cur;

	if (!begin_list || !*begin_list)
		return ;
	cur = *begin_list;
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
