#include <cs50.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

const int buffersize = 512;

int main(int argc, char *argv[])
{
    FILE *img;
    // Accept a single command-line argument
    if (argc != 2)
    {
        printf("Usage: ./recover FILE\n");
        return 1;
    }

    // Open the memory card
    FILE *card = fopen(argv[1], "r");
    if (!card)
    {
        return 1;
    }

    // Create a buffer for a block of data
    uint8_t buffer[buffersize];
    int file_count = 0;
    char filename[8];
    bool firstjpg = true;
    bool beginjpgblock = false;
    bool imgopen = false;
    // While there's still data left to read from the memory card
    while (fread(buffer, 1, buffersize, card) == buffersize)
    {
        // Create JPEGs from the data
        if (buffer[0] == 0xff && buffer[1] == 0xd8 && buffer[2] == 0xff &&
            (buffer[3] & 0xf0) == 0xe0)
        {

            // if first jpg open file
            if (firstjpg == true)
            {
                beginjpgblock = true;
                sprintf(filename, "%03i.jpg", file_count);
                img = fopen(filename, "w");
                if (!img)
                {
                    return 1;
                }
                else
                {
                    file_count++;
                    firstjpg = false;
                    imgopen = true;
                }
            }
            else
            {
                fclose(img);
                imgopen = false;
                sprintf(filename, "%03i.jpg", file_count);
                img = fopen(filename, "w");
                if (!img)
                {
                    return 1;
                }
                else
                {
                    file_count++;
                    imgopen = true;
                }
            }
        }
        if ((beginjpgblock == true) && (imgopen == true))
        {
            fwrite(&buffer, 1, buffersize, img);
        }
    }
    if (imgopen == true)
    {
        fclose(img);
        imgopen = false;
    }
    fclose(card);
}
