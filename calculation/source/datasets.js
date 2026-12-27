import {gunzipSync} from 'fflate'
const raw=Uint8Array.from(atob(DATASET),c=>c.charCodeAt(0))
export const sets=JSON.parse(new TextDecoder().decode(gunzipSync(raw)))
export let current=1
export function toggle(){current=1-current}
