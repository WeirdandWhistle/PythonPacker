#include <cstdint>
#ifndef BASE
#define BASE 

    // --- main ---
    typedef struct {
        uint8_t type;
        uint32_t cert_length;
        unsigned char* cert;
    } Cert;

#endif