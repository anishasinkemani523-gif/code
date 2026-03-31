const subjects = ["htmlcssjs","python","database","nepal parichaya","networking","sscc","personality development","dti"]
console.log(`I read ${subjects[0]}`)
console.log(`I read ${subjects[1]}`)
console.log(`I read ${subjects[2]}`)
console.log(`I read ${subjects[3]}`)

for (i=0;i<subjects.length;i++){
    console.log(`I read ${subjects[i]}`)
}

let j = 0;
while(j<subjects.length){
    console.log(`I read ${subjects[0]}`)
    j++
}

let k = 0;
for(;k<subjects.length;){
    console.log(subjects[k])
    k++
}

const subject = ["htmlcssjs","python","database","pd"]
// how to find length of array
console.log({size:subject.length})

//i want o/p htmlcssjs,python,database,pd
console.log({tostring:subject.toString()})

//I want o/p htmlcssjs@python@database@pd
console.log({join:subject.join("@")})

//I want to remove last element of array
console.log({oldsubjects:subject})
subject.pop()
console.log({lastEleremoved:subject})

//I want to remove first element of array
subject.shift()
console.log({firstelement:subject})

//add element to end of array
subject.push("sscc")
console.log({subject})

//add element to start of array
subject.unshift("java")
console.log({subject})

//forloop in
const person = {fname: "Ram", dobYear: 2000}

for (let dobYear in person){
    
    person["age"] =  2026-person[dobYear]
}
console.log({person})

const years = [2000,2005,2009]
for(let year of years){
    console.log({age:2026-year})
}