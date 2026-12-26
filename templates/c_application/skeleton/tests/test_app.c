#include "{{PROJECT_SLUG}}/app.h"

#include <string.h>

static int failures;

static void check(bool passed, const char *what)
{
    if (!passed) {
        (void)fprintf(stderr, "FAIL: %s\n", what);
        failures++;
    }
}

/* Runs the program and checks its status and its one line of output. */
static void check_run(int argc, char *const argv[], int status,
                      const char *output, const char *what)
{
    char text[128] = "";
    FILE *out = tmpfile();
    FILE *err = tmpfile();

    if (out == nullptr || err == nullptr) {
        check(false, "temporary files are available");
    } else {
        const int actual = {{PROJECT_SLUG}}_run(argc, argv, out, err);

        rewind(out);
        if (fgets(text, sizeof text, out) == nullptr) {
            text[0] = '\0';
        }
        check(actual == status && strcmp(text, output) == 0, what);
    }
    if (out != nullptr) {
        (void)fclose(out);
    }
    if (err != nullptr) {
        (void)fclose(err);
    }
}

/* A stream open only for reading refuses the output. */
static void check_unwritable_output(void)
{
    char name[] = "{{PROJECT_SLUG}}";
    FILE *out = fopen("/dev/null", "r");

    if (out == nullptr) {
        check(false, "/dev/null is available");
        return;
    }
    check({{PROJECT_SLUG}}_run(1, (char *[]){name, nullptr}, out, stderr) == 1,
          "reports output that cannot be written");
    (void)fclose(out);
}

int main(void)
{
    char name[] = "{{PROJECT_SLUG}}";
    char version[] = "--version";
    char wrong[] = "--wrong";

    check_run(1, (char *[]){name, nullptr}, 0,
              "{{PROJECT_SLUG}}: replace this example.\n", "runs");
    check_run(2, (char *[]){name, version, nullptr}, 0,
              "{{PROJECT_SLUG}} {{VERSION}}\n",
              "prints its version");
    check_run(2, (char *[]){name, wrong, nullptr}, 2, "",
              "refuses an unknown option");
    check_unwritable_output();

    return failures == 0 ? 0 : 1;
}
