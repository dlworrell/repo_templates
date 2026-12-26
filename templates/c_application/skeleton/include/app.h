#ifndef {{PROJECT_SLUG_UPPER}}_APP_H
#define {{PROJECT_SLUG_UPPER}}_APP_H

#include <stdio.h>

/*
 * Runs the program. Writes normal output to out and messages about mistakes to
 * err. Returns the exit status: 0 for success, 1 when output could not be
 * written, 2 for a wrong command line.
 */
int {{PROJECT_SLUG}}_run(int argc, char *const argv[], FILE *out, FILE *err);

#endif
