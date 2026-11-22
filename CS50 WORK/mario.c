#include <stdio.h>
#include <cs50.h>

//void print_row(int length);
void print_dot(int ldot);
void print_hash(int lhash);

int main(void)


{
int height;
int mdot =2;
int hdot;
    do
    {
    height = get_int("Height: ");
    }
    while (height < 1 || height > 8);
hdot = height;
  for (int i = 0; i < height; i++)
    {
        print_dot(hdot - 1);
        hdot--;
        print_hash(i + 1);
        print_dot(mdot);
        print_hash(i + 1);
        printf("\n");
    }


}




void print_hash(int lhash)
{
    for (int i = 0; i < lhash; i++)
    {
        printf("#");
    }
   // printf("\n");
}

void print_dot(int ldot)
{
    for (int i = 0; i < ldot; i++)
    {
        printf(" ");
    }
   // printf("\n");
}



