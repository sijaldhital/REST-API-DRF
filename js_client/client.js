const contentContainer = document.getElementById('content-container')
const loginForm = document.getElementById('login-form')
const searchForm = document.getElementById('search-form')
const baseEndpoint = 'http://localhost:8000/api/'
if (loginForm) {
    // handle this login form 
    loginForm.addEventListener('submit', handleLogin)
}
if (searchForm) {
    // handle this search form 
    searchForm.addEventListener('submit', handleSearch)
}

function handleLogin(event) {
    // console.log(event)
    event.preventDefault()
    const loginEndpoint = `${baseEndpoint}token/` 
    // loading whatever is in the form data into an object 
    let loginFormData = new FormData(loginForm)
    let loginObjectData = Object.fromEntries(loginFormData)
    let bodyStr = JSON.stringify(loginObjectData)
    // console.log(loginObjectData, bodyStr)

    const options = {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: bodyStr
    }
    fetch(loginEndpoint, options)          // It returns a Promise that will eventually resolve/success to a Response object.

    .then(response => {         
        // console.log(response)            // Response object (metadata only).. the body of the HTTP response is still a stream, not a fully read object.
        return response.json()          // another promise... To get the actual data, you have to read the stream
    })

    .then(authData => {
        handleAuthData(authData, getProductList)
    })                                 
    .catch(err => {
        console.log('error', err)
    })
}

function handleSearch(event) {
    event.preventDefault()
    let formData = new FormData(searchForm)
    let data = Object.fromEntries(formData)
    let searchParams = new URLSearchParams(data)

    const endpoint = `${baseEndpoint}search/?${searchParams}` 
    const headers = {
         'Content-Type': 'application/json',
    }
    const authToken = localStorage.getItem('access') 
    if (authToken) {
        headers['Authorization'] = `Bearer ${authToken}`
    }
    const options = {
        method: 'GET',
        headers: headers,
        }
    fetch(endpoint, options)          // It returns a Promise that will eventually resolve/success to a Response object.

    .then(response => {                 
        return response.json()         
    })

    .then(data => {
        writeToContainer(data)
    })                                 
    .catch(err => {
        console.log('error', err)
    })

}


function handleAuthData(authData, callback) {
    localStorage.setItem('access', authData.access)
    localStorage.setItem('refresh', authData.refresh)
    if (callback) {
        callback()
    }
}

function writeToContainer(data){   
    if (contentContainer) {
        contentContainer.innerHTML = '<pre>' + JSON.stringify(data, null, 2) + '</pre>'  // Changes the HTML content inside that DOM element.....JSONstringify(value, replacer, space)

    }
}

function getFetchOptions(method, body) {
     return {
        method: method === null ? 'GET': method,            // like python if/else....condition ? value_if_true : value_if_false
        headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${localStorage.getItem('access')}`
        },
        body: body ? body: null
    }
}

function isTokenNotValid(jsonData) {
    if (jsonData.code && jsonData.code === 'token_not_valid') {
        // run a refresh token fetch
        alert('Please login again')
        return false
    }
    return true
}

function validateJWTToken() {
    // fetch
    const endpoint = `${baseEndpoint}token/verify/`
    const options = {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            token: localStorage.getItem('access')
        })
    }
    fetch(endpoint, options)
    .then(response=>response.json())
    .then(x=> {
        // refresh token
    })
}

function getProductList(){
    const endpoint = `${baseEndpoint}products/`
    const options = getFetchOptions()
    fetch(endpoint, options)
    .then(response => {
        return response.json()                          // convert to js object
})    
    .then(data => {
        const validData =isTokenNotValid(data)
        if (validData) {
             writeToContainer(data)
        }
    })

}
validateJWTToken()
// getProductList




const searchClient = algoliasearch('GK3M77PIYZ', 'c7a4c280e87fa3898e964c29166c52f3');

// Render the InstantSearch.js wrapper
// Replace INDEX_NAME with the name of your index.
const search = instantsearch({
  indexName: 'cfe_Product',
  searchClient,
});

search.addWidgets([
  instantsearch.widgets.searchBox({
    container: '#searchbox',
  }),

 instantsearch.widgets.clearRefinements({
     container: "#clear-refinements"
 }),

instantsearch.widgets.refinementList({
    container: "#user-list",
    attribute: "user_info",
}),

instantsearch.widgets.refinementList({
    container: "#public-list",
    attribute: "public",
}),

  instantsearch.widgets.hits({
    container: '#hits',
    templates: {
        item: `<div>
                     <div>{{#helpers.highlight}}{ "attribute": "title" }{{/helpers.highlight}}</div>
                    <div>{{#helpers.highlight}}{ "attribute": "body" }{{/helpers.highlight}}</div>

                    <p>{{ user }}</p><p>{{ public }}</p><p>\${{ price }}</p>
               </div>`
    }
  })
]);

search.start();









// async function fetchData() {
//   try {
//     const response = await fetch("https://api.example.com/data", {
//       method: "GET", // or "POST"
//       headers: {
//         "Content-Type": "application/json"
//       }
//     });

//     if (!response.ok) {
//       throw new Error(`HTTP error! Status: ${response.status}`);
//     }

//     const data = await response.json();
//     console.log(data);
//   } catch (error) {
//     console.error("Error fetching data:", error);
//   }
// }

// fetchData();
