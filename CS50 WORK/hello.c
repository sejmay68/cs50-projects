#include <cs50.h>
#include <stdio.h>

int main(void)
{
    string first_name = get_string("What's your first name? ");
    string last_name = get_string("What's your last name? ");
    int age = get_int("How old are you? ");
    string phone_number = get_string("What's your phone number?");

    printf("First Name: %s\n", first_name);
    printf("Last Name: %s\n", last_name);
    printf("Age: %i\n", age);
    printf("Phone Number: %s\n", phone_number);
}