#include <stdio.h>
#include <string.h>

void copier_nom(char *entree) {
    char buffer[16];
    // Faille : strcpy ne vérifie pas la taille (dépassement de tampon)
    strcpy(buffer, entree);
    printf("Bonjour %s\n", buffer);
}

int main() {
    copier_nom("UnNomBeaucoupTropLongPourLeBufferDe16Octets");
    return 0;
}
