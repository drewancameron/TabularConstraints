# Run in studies/PMC11665452 with Rscript --vanilla verify.R
source("../../R/constraints.R")
m <- read.csv("inputs.csv")
M <- profile_model(m)
nonref <- which(m$reference == 0L)
target <- as.matrix(m[nonref, c("aor", "al", "au")])
rownames(target) <- paste0(m$variable[nonref], m$level[nonref])
colnames(target) <- c("estimate","lower","upper")
stopifnot(identical(rownames(target),colnames(M$X)[-1]))
wide <- pmax(.0005, pmin(.02, .05*target))
dim(wide) <- dim(target)
read_group <- function(path){
  d <- read.csv(path, stringsAsFactors=FALSE)
  vars <- names(M$grid)
  keys <- function(df) do.call(paste,c(df[vars],sep="|"))
  ids <- match(keys(d), keys(M$grid))
  stopifnot(!anyNA(ids),!anyDuplicated(ids))
  counts <- matrix(0,nrow(M$grid),2,dimnames=list(NULL,outcomes))
  counts[ids,] <- as.matrix(d[outcomes])
  check_counts(M,counts)
  counts
}
verify <- function(counts){
  B <- refit(M,counts)
  got <- as.matrix(B[-1,])
  # Rebuild every crude comparison from the same verified integer table.
  for(v in names(M$grid)){
    k <- which(m$variable==v & m$reference==0)
    single <- profile_model(m,reformulate(v))
    crude <- as.matrix(refit(single,counts)[-1,])
    stopifnot(max(abs(crude-as.matrix(m[k,c("cor","cl","cu")]))) <= .0005)
  }
  got
}
for(prefix in c("trial","refined")){
  got <- verify(read_group(paste0(prefix,".csv")))
  independent <- read.csv(paste0(prefix,"_fit.csv"))
  stopifnot(max(abs(got-as.matrix(independent))) < 1.e-8)
  cat(prefix,"complete adjusted rows within wider band",sum(rowSums(abs(got-target) <= wide)==3),"of",nrow(target),"\n")
}
stopifnot(all(abs(got-target)<=wide))
result <- data.frame(m[nonref,c("variable","level","aor","al","au")],got,
                     delta_estimate=got[,1]-target[,1],delta_lower=got[,2]-target[,2],
                     delta_upper=got[,3]-target[,3],tol_estimate=wide[,1],tol_lower=wide[,2],
                     tol_upper=wide[,3],printed=rowSums(abs(got-target)<=.0005)==3,
                     wider=rowSums(abs(got-target)<=wide)==3)
write.csv(result,"verified.csv",row.names=FALSE)
print(max(abs(got-target)))

all_splits <- read.csv("splits.csv", stringsAsFactors=FALSE)
groups <- split(all_splits,all_splits$male_good_knowledge_in_controls)
stopifnot(identical(names(groups), as.character(0:5)))
original <- read_group("refined.csv")
for(k in names(groups)){
  d <- groups[[k]]
  index <- match(do.call(paste,d[names(M$grid)]),do.call(paste,M$grid))
  stopifnot(!anyNA(index), !anyDuplicated(index))
  combined <- original*0
  combined[index,] <- as.matrix(d[outcomes])
  stopifnot(all(rowSums(combined)==rowSums(original)))
  stopifnot(sum(combined[M$grid$sex=="Male" & M$grid$knowledge=="Good","controls"])==as.integer(k))
  rerun <- verify(combined)
  stopifnot(max(abs(rerun-got))<1.e-8,all(abs(rerun-target)<=wide))
}
cat("Verified all 6 attainable integers for the Table 5-only illustration.\n")

# Descriptive constraints. The 1st and 3rd experience cut points are
# labeled differently in Table 1. Only their numerical totals are compared.
desc <- c(142,47,21, 14,196, 92,97,13,8, 83,100,27, # Table 1
          26,167,17,17,193,92,118,                     # Table 3
          168,42)                                     # Table 4
stopifnot(identical(which(m$cases+m$controls!=desc),20:21))
t2 <- c(136,74)
t5 <- colSums(original)
stopifnot(all(t5==c(102,108)),all(t5!=t2),all(t5!=rev(t2)))
print(rbind(table2=t2,table5=t5))
print(cbind(table4=desc[20:21],table5=(m$cases+m$controls)[20:21]))
