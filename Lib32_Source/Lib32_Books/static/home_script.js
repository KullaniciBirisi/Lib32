function filter_book(){
    let filter = document.getElementById("search").value

    fetch(`/filter-book/?filter=${filter}`)
    .then(response => response.json())
    .then(data => {
        console.log(data)

        let container = document.getElementById("list")
        container.innerHTML = ""

        data.books.forEach(book => {
        
            container.innerHTML += (`<li class="one_list" data-slug="${book.slug}">
                    <div class="name">${book.name}</div>
                    <div class="author">${book.author}</div>
                    <div class="publishing_house">${book.publishing_house}</div>
                    <div class="page_count">${book.page_count}</div>
                    <div class="is_borrowed">${book.is_borrowed}</div>
                </li>`)
        })

    }) 
}

document.addEventListener("DOMContentLoaded", function() {
document.getElementById("list").addEventListener("click", function (list_click) {
        let item = list_click.target.closest(".one_list")

        if(item) {
            let slug = item.dataset.slug
            window.location.href = `/${slug}`
        }
    })
})

document.addEventListener("DOMContentLoaded", function() {
document.getElementById("clickLogo").addEventListener("click", function (logo_click) {
        window.location.href = `/`            
    })
})