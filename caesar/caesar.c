#include <ctype.h>
#include <cs50.h>
#include <math.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

int main(int argc, string argv[])
{
    // Make sure program was run with just one command-line argument
    if (argc != 2)
    {
        printf("Missing command-line argument\n");
        return 1;
    }

    // Make sure every character in argv[1] is a digit
    for (int i = 0; i < strlen(argv[1]); i++)
    {
        if (!isdigit(argv[1][i]))
        {
            printf("Usage: ./caesar key\n");
            return 1;
        }
    }

    // Convert argv[1] from a `string` to an `int`
    int key = atoi(argv[1]);

    // Prompt user for plaintext
    string name = get_string("Plaintext: ");
printf("Ciphertext: ");
    // For each character in the plaintext:
    for (int j = 0, n = strlen(name); j < n; j++)
    {
        if (isupper(name[j]))
        {
            printf("%c", (name[j] - 'A' + key) % 26 + 'A');
        }
        else if (islower(name[j]))
        {
            printf("%c", (name[j] - 'a' + key) % 26 + 'a');
        }
        else
        {
            printf("%c", name[j]);
        }
    }

   printf("\n");
    return 0;
}
