export type Minutes = number & { __brand: 'Minutes' }

export type ISODate = `${number}-${number}-${number}` & { __brand: 'ISODate' }

export type ISODateTime =
  `${number}-${number}-${number}T${number}:${number}:${number}Z` & {
    __brand: 'ISODateTime'
  }
