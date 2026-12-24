from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.error_error_upstream_provider import ErrorErrorUpstreamProvider
from typing import cast

if TYPE_CHECKING:
  from ..models.error_error_upstream_body_type_0 import ErrorErrorUpstreamBodyType0





T = TypeVar("T", bound="ErrorErrorUpstream")



@_attrs_define
class ErrorErrorUpstream:
    """ The channel's own answer, kept in full. Present when Booking.com refused or failed the call (`booking_rejected`,
    `booking_error`, `booking_create_partial`, `booking_rate_limited`, `connection_reauth_required`). `body` is
    Booking.com's `errors` / `warnings` (with their codes) and `ruid`, or the XML / text it sent, capped at 4 KB. It is
    stored with the request, so quoting `request_id` to support is enough — no need to resend the call.

        Example:
            {'provider': 'booking', 'status': 400, 'body': {'errors': [{'code': 1006, 'message': 'Invalid legal entity
                id'}], 'warnings': [], 'ruid': 'UmFuZG9tSVYkc2RlIyh9YW1'}}

        Attributes:
            provider (ErrorErrorUpstreamProvider): The channel that answered.
            status (int | None): The HTTP status Booking.com answered with.
            body (ErrorErrorUpstreamBodyType0 | str): Booking.com's body. A JSON envelope reduced to `errors`, `warnings`,
                `error` and `ruid`; an XML or text body as written. A JSON body over 4 KB comes back as truncated text.
     """

    provider: ErrorErrorUpstreamProvider
    status: int | None
    body: ErrorErrorUpstreamBodyType0 | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.error_error_upstream_body_type_0 import ErrorErrorUpstreamBodyType0
        provider = self.provider.value

        status: int | None
        status = self.status

        body: dict[str, Any] | str
        if isinstance(self.body, ErrorErrorUpstreamBodyType0):
            body = self.body.to_dict()
        else:
            body = self.body


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "provider": provider,
            "status": status,
            "body": body,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.error_error_upstream_body_type_0 import ErrorErrorUpstreamBodyType0
        d = dict(src_dict)
        provider = ErrorErrorUpstreamProvider(d.pop("provider"))




        def _parse_status(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        status = _parse_status(d.pop("status"))


        def _parse_body(data: object) -> ErrorErrorUpstreamBodyType0 | str:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                body_type_0 = ErrorErrorUpstreamBodyType0.from_dict(data)



                return body_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ErrorErrorUpstreamBodyType0 | str, data)

        body = _parse_body(d.pop("body"))


        error_error_upstream = cls(
            provider=provider,
            status=status,
            body=body,
        )


        error_error_upstream.additional_properties = d
        return error_error_upstream

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
