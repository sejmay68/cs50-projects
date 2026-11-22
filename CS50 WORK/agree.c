#include <stdio.h>
#include <cs50.h>

int main(void)
{
    char c = get_char("Do you agree, sir?");
    if (c=='y' || c=='Y')
    {
        printf("Agreed. Enter, I pray you.\n");
    }
    else if (c=='n' || c=='N')
    {
        printf("Not Agreed. You will be voted out\n");
    }
}