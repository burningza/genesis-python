/*===== SHOW NAVBAR =====*/

const showNavbar = (toggleId, navId, bodyId, headerId) => {
    const toggle = document.getElementById(toggleId),
    nav = document.getElementById(navId),
    bodypd = document.getElementById(bodyId),
    headerpd = document.getElementById(headerId)

    if(toggle && nav && bodypd && headerpd) {
        // Click event
        toggle.addEventListener('click', () => {
            nav.classList.toggle('show')
            toggle.classList.toggle('fa-times-circle')
            bodypd.classList.toggle('body-pd')
            headerpd.classList.toggle('body-pd')
        })

        // Keyboard event (Enter/Space for accessibility)
        toggle.addEventListener('keydown', (e) => {
            if (e.key === 'Enter' || e.key === ' ') {
                e.preventDefault()
                nav.classList.toggle('show')
                toggle.classList.toggle('fa-times-circle')
                bodypd.classList.toggle('body-pd')
                headerpd.classList.toggle('body-pd')
            }
        })
    }
}

showNavbar('header-toggle','nav-bar','page-content','header')

const linkColor = document.querySelectorAll('.nav__link')

function colorLink(){
    if(linkColor){
        linkColor.forEach(l=> l.classList.remove('active'))
        this.classList.add('active')
    }
}
linkColor.forEach(l=> l.addEventListener('click', colorLink))