# CompSciTrail — Computing Science Toolkit

The public homepage is built in `src/pages/HomePage.tsx`. Shared UI components live in `src/components/common/`, and API/authentication helpers live in `src/lib/`.

## Run the website

From this `frontend` folder, install dependencies once with `npm install`, then start the development website with `npm run dev`. Open the local address printed by Vite (usually `http://localhost:5173`).

The application entry point is `src/main.tsx`; the HTML shell is `index.html`. To create a production build, run `npm run build`.

The regional choices and starter topic cards are editable sample content pending the client's final curriculum and collection list. Set `VITE_API_BASE_URL` when connecting this website to the backend.
