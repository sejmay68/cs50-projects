#include <cs50.h>
#include <stdio.h>

int main(void)
{
    // TODO: Prompt for start size
   int s=0;
  do
  {
      s = get_int("Enter Positive Integer gt 9 for Start Size: ");
  }
  while (s <= 9);
 printf("Start Size: %i\n", s);
    // TODO: Prompt for end size
 int e=0;
  do
  {
      e = get_int("Enter Positive Integer gt 9 for End Size: ");
  }
  while (e <= 9);
   printf("End Size: %i\n", e);

    // TODO: Calculate number of years until we reach thresholdi=(s/3)-(s/4);
    int i=0;  // Annual Increase
    i = (s/3)-(s/4);
     printf("Annual Increase: %i\n", i);

    int y=0; // Number of year to reach threshold
    y = (e-s)/i;

    // TODO: Print number of years
    printf("Years: %i\n", ay);
}
