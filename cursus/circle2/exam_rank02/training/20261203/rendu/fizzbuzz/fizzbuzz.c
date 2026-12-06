#include<unistd.h>
void itoa(int i)
{
	char a;
	if (i >= 10) {
		itoa(i/10);
	}
	a = (i%10) + '0';
	write(1, &a, 1);
}

int main()
{
	int i = 1;
	while(i <= 100)
	{
		if (i % 3 == 0 && i % 5 == 0)
		{
			write(1, "fizzbuzz\n", 9);
		}
		else if (i % 3 == 0)
		{
			write(1, "fizz\n", 5);
		}
		else if (i % 5 == 0)
		{
			write(1, "buzz\n", 5);
		} else {
			itoa(i);
			write(1, "\n", 1);
		}
		i++;
	}
	return 0;
}
