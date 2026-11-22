#include <stdio.h>
#include <cs50.h>
#include <string.h>

int main(void)

{
long ccnum = get_long("Credit Card Number: ");
//printf("ccnum = %ld\n",ccnum);
int ccnum_2;
int ccnum_1;
int digits = 0;
long temp = ccnum;
char flag = '0';
char flag1 = '0';
int cctot = 0;
int checksum;
int rem = 0;
    do
    {
        rem = temp % 10;
        //printf("rem = %i\n", rem);
    temp /= 10;
    //printf("temp = %ld\n",temp);
    if (temp > 9 && temp < 100 && flag == '0')
    {
        ccnum_2 = temp;
        //printf("ccnum_2 = %d\n",ccnum_2);
        flag = '1';
    }

     if (temp > 0 && temp < 10 && flag1 == '0' )
    {
        ccnum_1 = temp;
        //printf("ccnum_1 = %d\n",ccnum_1);
        flag1 = '1';
    }







    digits++;
    int even = digits % 2;
    if (even == 0)
{
    rem *= 2;
    if (rem > 9)
    {
        cctot += (rem / 10) + (rem % 10);
    }
    else
    {
        cctot += rem;
    }
}
else
{
    cctot += rem;
}

//    printf("cctot = %i\n", cctot);
//    printf("rem = %i\n", rem);
//    printf("digits = %i\n", digits);
    }
    while (temp != 0);

 string cctype;

 //printf("Length of Credit Card = %d\n",digits);
//printf("ccnum_2 = %i\n", ccnum_2);
 switch (ccnum_2)
 {
    case 34: if (digits == 15 && ccnum_2 == 34)
    {
        cctype = "AMEX";
        break;
    }
    case 37: if (digits == 15 && ccnum_2 == 37)
    {
        cctype = "AMEX";
        break;
    }
    case 51: if (digits == 16  && ccnum_2 == 51)
    {
        cctype = "MASTERCARD";
        break;
    }
    case 52: if (digits == 16   && ccnum_2 == 52)
    {
        cctype = "MASTERCARD";
        break;
    }
    case 53: if (digits == 16  && ccnum_2 == 53)
    {
        cctype = "MASTERCARD";
        break;
    }
    case 54: if (digits == 16  && ccnum_2 == 54)
    {
        cctype = "MASTERCARD";
        break;
    }
    case 55: if (digits == 16   && ccnum_2 == 55)
    {
        cctype = "MASTERCARD";
        break;
    }
    default:

        cctype = "INVALID";
        break;

 }
switch (ccnum_1)
{
    case 4: if (digits == 13 || digits == 16)
    {
        cctype = "VISA";
        break;
    }

        break;
}
    checksum = cctot % 10;
    if (checksum != 0 && strcmp(cctype, "INVALID")!=0)
    {
        cctype = "INVALID";
    }
//printf("%i\n", checksum);
//printf("ccnum_2 = %d\n", ccnum_2);
printf("%s\n", cctype);

}



