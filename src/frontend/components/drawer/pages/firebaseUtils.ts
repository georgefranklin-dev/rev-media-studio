// REV Media Studio: the online "interactions" service of the original FreeShow (its own Firebase
// project) is switched off. These stubs keep the same API but never touch the network.
// Interactions and the remote clicker over the internet are therefore unavailable;
// the local network remote (Connection settings) keeps working.

export async function createInteractionDb(_dbid: string, _secret: string, _initialData: any): Promise<boolean> {
    return false
}

export async function updateInteractionDb(_dbid: string, _secret: string, _updateData: any): Promise<boolean> {
    return false
}

export async function deleteInteractionDb(_dbid: string, _secret: string): Promise<boolean> {
    return false
}

export async function getInteractionDb(_dbid: string, _secret: string): Promise<any> {
    return null
}

export function subscribeInteraction(_dbid: string, _secret: string, _callback: (data: any | null) => void): () => void {
    return () => {}
}
