# Independent check of the Excel term assurance pricing model.
# Only the mortality rates are read from the workbook; all pricing is redone here.

library(readxl)

file <- "Term_assurance_pricing_model.xlsx"

# 1. Mortality table (columns A:B; title and header rows are dropped)
raw <- read_excel(file, sheet = "Mortality Table",
                  range = cell_cols("A:B"), col_names = FALSE,
                  col_types = "text")
mort <- data.frame(age = suppressWarnings(as.numeric(raw[[1]])),
                   qx  = suppressWarnings(as.numeric(raw[[2]])))
mort <- mort[complete.cases(mort), ]

stopifnot(nrow(mort) > 0,
          !any(duplicated(mort$age)),
          all(mort$qx >= 0 & mort$qx <= 1))

# 2. Pricing function (defaults = base case)
price <- function(age = 30, term = 20, SA = 1000000, i = 0.06,
                  initial = 3000, renewal = 500, comm = 0.10, mult = 1) {
  q <- mort$qx[match(age + 0:(term - 1), mort$age)]
  if (anyNA(q)) stop("Age outside the mortality table")
  q <- pmin(1, q * mult)
  
  v     <- 1 / (1 + i)
  alive <- cumprod(c(1, 1 - q[-term]))   # alive at start of each year
  disc  <- v^(0:(term - 1))              # start-of-year discount factors
  
  benefit <- SA * sum(disc * v * alive * q)
  annuity <- sum(disc * alive)
  renew   <- renewal * (annuity - 1)     # from year 2 only
  
  list(net   = benefit / annuity,
       gross = (benefit + initial + renew) / (annuity * (1 - comm)),
       prob  = sum(alive * q) + alive[term] * (1 - q[term]))
}

# 3. Compare with the Excel results
check <- function(test, r_value, excel, tol = 0.01) {
  data.frame(test = test, R = round(r_value, 2), Excel = excel,
             result = ifelse(abs(r_value - excel) <= tol, "PASS", "FAIL"))
}

base <- price()

results <- rbind(
  check("Base net",           base$net,                 1548.39),
  check("Base gross",         base$gross,               2506.79),
  check("Term 1 gross",       price(term = 1)$gross,    4357.44),
  check("Term 2 gross",       price(term = 2)$gross,    3023.93),
  check("Term 2 net",         price(term = 2)$net,       934.51),
  check("Term 1 probability", price(term = 1)$prob, 1, 1e-8),
  check("Term 40 probability", price(term = 40)$prob, 1, 1e-8),
  check("Mortality 300% probability", price(mult = 3)$prob, 1, 1e-8),
  check("Age 65 term 40 probability",
        price(age = 65, term = 40)$prob, 1, 1e-8),
  check("Interest 4%",        price(i = 0.04)$gross,    2592.24),
  check("Interest 8%",        price(i = 0.08)$gross,    2434.65),
  check("Mortality 80%",      price(mult = 0.8)$gross,  2163.40),
  check("Mortality 120%",     price(mult = 1.2)$gross,  2849.61),
  check("Term 15",            price(term = 15)$gross,   2262.39),
  check("Term 25",            price(term = 25)$gross,   2887.38),
  check("Renewal 250",        price(renewal = 250)$gross, 2252.09),
  check("Renewal 750",        price(renewal = 750)$gross, 2761.49)
)

# 4. Age analysis
ages  <- seq(20, 60, 5)
net   <- c(963.96, 1141.32, 1548.39, 2374.67, 3799.69,
           5971.03, 9124.36, 13596.99, 20138.63)
gross <- c(1856.77, 2054.02, 2506.79, 3425.92, 5011.25,
           7427.26, 10936.21, 15913.05, 23191.90)

for (k in seq_along(ages)) {
  p <- price(age = ages[k])
  results <- rbind(results,
                   check(paste("Age", ages[k], "net"),   p$net,   net[k]),
                   check(paste("Age", ages[k], "gross"), p$gross, gross[k]))
}

# 5. Probability check: deaths within term + survival = 1
results <- rbind(results, check("Probability total", base$prob, 1, 1e-8))

print(results, row.names = FALSE)
cat("\nPassed:", sum(results$result == "PASS"), "of", nrow(results), "\n")

write.csv(results, "validation_results.csv", row.names = FALSE)
