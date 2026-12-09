import { get as getStore } from "svelte/store"
import { activePopup, alertMessage, special } from "../stores"

// REV Media Studio: the internet remote clicker used FreeShow's own online database (Firebase).
// It is switched off here, so nothing is sent to that service. The remote on the local
// network (Connection settings) is not affected.

export async function startRemoteController(_id?: string) {
    alertMessage.set("O controle remoto pela internet não está disponível no REV Media Studio. Use o controle pela rede local (Conexão).")
    activePopup.set("alert")
    special.update((a) => ({ ...a, remoteController: false }))
}

export async function stopRemoteController(_id?: string) {}

// disable if last used is more than two weeks ago (14 + 1 days)
const ONE_DAY_MS = 24 * 60 * 60 * 1000
export function autoDisableRemoteController() {
    const lastUsed = getStore(special).remoteControllerLastUsed
    if (lastUsed && Date.now() - lastUsed > ONE_DAY_MS * 15) {
        special.update((a) => {
            delete a.remoteController
            delete a.remoteControllerLastUsed
            return a
        })
    }
}
