#include "{{PROJECT_SLUG}}/app.h"

#include <string.h>

int {{PROJECT_SLUG}}_run(int argc, char *const argv[], FILE *out, FILE *err)
{
    const char *message = "{{PROJECT_SLUG}}: replace this example.\n";

    if (argc == 2 && strcmp(argv[1], "--version") == 0) {
        message = "{{PROJECT_SLUG}} " PACKAGE_VERSION "\n";
    } else if (argc > 1) {
        (void)fputs("usage: {{PROJECT_SLUG}} [--version]\n", err);
        return 2;
    }
    if (fputs(message, out) == EOF || fflush(out) == EOF) {
        return 1;
    }
    return 0;
}
