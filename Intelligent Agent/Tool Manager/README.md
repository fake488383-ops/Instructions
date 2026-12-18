# Tool Manager

Yeh tamam Engineers ke liye centralized shared tools location hai.

## Tool Access and Installation Workflow

1. Jis bhi Engineer/Intelligence ko kisi tool ki zaroorat ho, woh sab se pehle isi Tool Manager mein check karega ke required tool available hai ya nahi.
2. Agar tool Tool Manager mein available ho, woh usay use karega.
3. Agar tool available na ho, woh missing tool ki request Intelligent Agent ko report karega.
4. Intelligent Agent required tool ko install karega aur installation isi Tool Manager ke andar karega.
5. Installation ke baad tool Tool Manager mein available hoga aur tamam relevant Engineers/Intelligences usay apni zaroorat ke mutabiq use kar sakenge.

## Tool Usage and 30-Day Cleanup Policy

1. Har tool ki last-used date track ki jayegi.
2. Agar koi tool lagataar 30 din tak use nahi hota, toh Intelligent Agent usay Tool Manager se automatically remove karega.
3. Removal se pehle Intelligent Agent verify karega ke tool kisi active task ya currently running process ke liye use nahi ho raha.
4. Agar active task ya running process ki wajah se removal filhal safe na ho, toh tool ko temporary retain kiya jayega aur safe hote hi removal dobara ki jayegi.
5. Tool dobara required hone par Engineer request report karega aur Intelligent Agent usay Tool Manager mein reinstall karega.
6. Tool usage ki date update hoti rahegi, taake 30 din ki inactivity sahi tarah calculate ho.

## Folder Rules

- Tamam tools directly isi Tool Manager folder ke andar rakhe jayenge.
- Tool Manager ke andar category-wise, domain-wise ya kisi aur qisam ke subfolders nahi banaye jayenge.
- Tools ki files aur folders Tool Manager kholte hi seedhi list mein nazar aayenge.
- Tool Manager shared tools ka central location hai; har Engineer apni alag tool copy maintain nahi karega.
