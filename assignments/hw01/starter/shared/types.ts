export interface User { id: number; name: string }
export interface Channel { id: number; name: string }
export interface Message { id: number; channelId: number; userId: number; text: string; createdAt: string }
