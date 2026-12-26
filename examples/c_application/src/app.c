#include "example_app/app.h"

#include <string.h>

int example_app_run(int argc, char *const argv[], FILE *out, FILE *err)
{
    const char *message = "example_app: replace this example.\n";

    if (argc == 2 && strcmp(argv[1], "--version") == 0) {
        message = "example_app " PACKAGE_VERSION "\n";
    } else if (argc > 1) {
        (void)fputs("usage: example_app [--version]\n", err);
        return 2;
    }
    if (fputs(message, out) == EOF || fflush(out) == EOF) {
        return 1;
    }
    return 0;
}
