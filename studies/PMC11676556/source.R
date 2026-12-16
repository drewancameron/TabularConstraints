# Rebuild grouped tables for the two supplementary SPSS checks.
# Only the model variables and fields required to verify their coding are read.
main <- function(pid,local=NULL) {
  folder <- file.path('studies',pid)
  m <- read.csv(file.path(folder,'inputs.csv'), colClasses='character')
  if(pid=='PMC11676556') {
    file <- 'pone.0316094.s001.sav'
    hash <- '46d2d09d859fa99c78ec5203352486fb6f5e19ae6c5ad7be49561a7e41d7c31c'
    source <- c(y='CodedMetSyn', sex='Gender', age='Agecoded', education='Educ',
                bmi='BicodedBMI', sitting='CodedSitting', exercise='Exercisebicoded', detail='PhysExercise')
    codes <- list(sex=1:2, age=1:6,education=1:4,bmi=1:2,sitting=1:2,exercise=1:2)
  } else {
    stopifnot(pid=='PMC11104620')
    file <- 'pgph.0003216.s001.sav'
    hash <- '8ddc51929fcc7b5d50c62c3dd1797b8f80aedddbebaa710a5e71b00c7f056897'
    source <- c(y='EPICUR',complications='PXCOMPLICATIONS',fgm='HISFGM',weight='BWrec',
                onset='LABORONSET',fluid='LIQIOURSTATUS',second='Dur_2nd',delivery='MODEOFDEL',
                grams='WEIGHT',minutes='DURATION2NDSTAGE')
    codes <- list(complications=1:0,fgm=1:0,weight=1:3,onset=0:1,fluid=0:1,second=0:1,delivery=0:1)
  }
  if (is.null(local)) {
    local <- tempfile(fileext='.sav')
    on.exit(unlink(local))
    url <- sprintf('https://pmc-oa-opendata.s3.amazonaws.com/%s.1/%s',pid,file)
    download.file(url,local,mode='wb',quiet=TRUE)
  }
  sha <- system2('shasum',c('-a','256',shQuote(local)),stdout=TRUE)
  stopifnot(substr(sha,1,64)==hash)
  dat <- haven::read_sav(local,col_select=tidyselect::all_of(unname(source)))
  x <- as.data.frame(lapply(dat[unname(source)],as.numeric))
  names(x) <- names(source)
  stopifnot(!anyNA(x), all(x$y %in% 0:1))
  if (pid=='PMC11676556') {
    stopifnot(all((x$detail==1)==(x$exercise==2)),
              all(table(x$detail)==c(406,62,30)),
              all(table(x$sex,x$exercise)[,1]==c(54,38)))
  } else {
    stopifnot(all(x$weight==1+(x$grams>=2500)+(x$grams>=4000)),
              sum(x$grams==4000)==5)
    print(table(x$minutes>=90,x$second))
    print(table(x$minutes>=90,x$y))
    print(table(x$grams>4000,x$y))
  }
  for (v in names(codes)) {
    x[[v]] <- factor(x[[v]],levels=codes[[v]],labels=m$level[m$variable==v])
  }
  stopifnot(!anyNA(x))
  grouped <- aggregate(cbind(cases=x$y,controls=1-x$y),by=x[names(codes)],FUN=sum)
  write.csv(grouped,file.path(folder,'profiles.csv'),row.names=FALSE)
}
args <- commandArgs(TRUE)
do.call(main,as.list(args))
