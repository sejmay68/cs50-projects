#include <cs50.h>
#include <stdio.h>

int main(void)
{
    int x = get_int("What's x, your most exalted majesty?");
    int y = get_int("What's y, your most exalted majesty?");

    if (x < y)
    {
        printf("Your most wondrous majesty, x is less than y\n");
    }
    else if (x > y)
    {
        printf("Your most wondrous majesty, x is greater than y\n");
    }
    else
    {
        printf("Your most wondrous majesty, x is equal to y\n");
    }
}