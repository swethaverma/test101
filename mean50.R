#!/usr/bin/env Rscript
# mean50.R
# Reads 50 numbers (from command-line args or stdin) and prints their mean.
# Usage:
#   echo -e "1\n2\n..." | Rscript mean50.R
#   Rscript mean50.R 1 2 3 ... 50

args <- commandArgs(trailingOnly = TRUE)

read_numbers <- function() {
  if (length(args) > 0) {
    nums <- as.numeric(args)
  } else {
    nums <- scan(file("stdin"), quiet = TRUE)
  }
  return(nums)
}

nums <- read_numbers()
if (length(nums) != 50) {
  cat(sprintf("Error: expected 50 numbers, got %d\n", length(nums)))
  quit(status = 1)
}
mean_val <- mean(nums)
cat(sprintf("Mean of %d numbers: %s\n", length(nums), mean_val))
